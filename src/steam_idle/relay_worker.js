// The user's own "letter box" for the phone remote (v4.5.9), see docs/REMOTE_API.md, "On the road".
//
// It runs in the Cloudflare account of the user. The PC keeps one line open to it, the phone drops a sealed
// letter, the box hands it to the PC and brings the answer back. It cannot read a letter: phone and PC
// encrypt with a key that never comes here. Nothing is stored and nothing is written to a log.
//
//   GET  /pc      WebSocket of the PC        message = id (16 bytes) + letter
//   POST /call    letter of a phone          PC's answer = id (16 bytes) + 1 byte (0 = letter, 1 = wrong key) + letter
//   GET  /health  {"relay": 1, "version": n, "pc": true|false}
//
// Every request needs "Authorization: Bearer <access key>"; all others get an empty 404. The PC has a key of
// its own (ACCESS_PC), so a phone that was locked out cannot take the PC's place.
import { DurableObject } from "cloudflare:workers";

const VERSION = 1;
const MAX_CALL = 16 * 1024;          // letters of a phone are small
const MAX_ANSWER = 1000 * 1024;
const WAIT_MS = 20000;
const MAX_OPEN = 32;                 // calls that wait for the PC at the same time
const HEADERS = { "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff" };

const say = (status, error) => Response.json({ error }, { status, headers: HEADERS });

async function allowed(request, keys) {
  const given = request.headers.get("Authorization") || "";
  if (!keys.every(Boolean) || !given.startsWith("Bearer ")) return false;
  const text = new TextEncoder();
  const [mine, ...good] = await Promise.all([given.slice(7), ...keys].map((v) => crypto.subtle.digest("SHA-256", text.encode(v))));
  return good.map((g) => crypto.subtle.timingSafeEqual(mine, g)).includes(true);
}

export default {
  async fetch(request, env) {
    const { pathname } = new URL(request.url);
    const known = { "/pc": "GET", "/call": "POST", "/health": "GET" }[pathname];
    if (known !== request.method || !(await allowed(request, pathname === "/pc" ? [env.ACCESS_PC] : [env.ACCESS_PC, env.ACCESS]))) {
      return new Response(null, { status: 404, headers: HEADERS });
    }
    if (pathname === "/call" && Number(request.headers.get("Content-Length") || 0) > MAX_CALL) return say(413, "too_large");
    return env.BOX.get(env.BOX.idFromName("main")).fetch(request);
  },
};

export class RelayBox extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    this.waiting = new Map();
    // Answers the PC's keep-alive without waking this object up.
    ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair("ping", "pong"));
  }

  line() {
    return this.ctx.getWebSockets().find((ws) => ws.readyState === WebSocket.OPEN);
  }

  async fetch(request) {
    const { pathname } = new URL(request.url);
    if (pathname === "/pc") return this.connect(request);
    if (pathname === "/call") return this.call(request);
    return Response.json({ relay: 1, version: VERSION, pc: Boolean(this.line()) }, { headers: HEADERS });
  }

  connect(request) {
    if ((request.headers.get("Upgrade") || "").toLowerCase() !== "websocket") return say(426, "websocket");
    for (const old of this.ctx.getWebSockets()) old.close(4001, "replaced");
    const [client, server] = Object.values(new WebSocketPair());
    this.ctx.acceptWebSocket(server);
    return new Response(null, { status: 101, webSocket: client });
  }

  async call(request) {
    const letter = new Uint8Array(await request.arrayBuffer());
    if (!letter.length || letter.length > MAX_CALL) return say(413, "too_large");
    const line = this.line();
    if (!line) return say(503, "pc_offline");
    if (this.waiting.size >= MAX_OPEN) return say(429, "busy");
    const id = crypto.getRandomValues(new Uint8Array(16));
    const name = id.join();
    const frame = new Uint8Array(16 + letter.length);
    frame.set(id);
    frame.set(letter, 16);
    let timer;
    const answer = new Promise((done) => {
      this.waiting.set(name, { done, line });
      timer = setTimeout(() => done(null), WAIT_MS);
    });
    try {
      line.send(frame);
      const got = await answer;
      if (!got) return say(504, "pc_silent");
      if (got[16] !== 0) return say(409, "wrong_key");
      return new Response(got.slice(17), { headers: { ...HEADERS, "Content-Type": "application/octet-stream" } });
    } catch {
      return say(503, "pc_offline");
    } finally {
      clearTimeout(timer);
      this.waiting.delete(name);
    }
  }

  webSocketMessage(_line, message) {
    if (typeof message === "string" || message.byteLength < 17 || message.byteLength > MAX_ANSWER) return;
    const got = new Uint8Array(message);
    this.waiting.get(got.slice(0, 16).join())?.done(got);
  }

  webSocketClose(line) {
    for (const call of this.waiting.values()) if (call.line === line) call.done(null);
  }

  webSocketError(line) {
    this.webSocketClose(line);
  }
}

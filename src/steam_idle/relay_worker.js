// The user's own "letter box" for the phone remote (v4.5.9), see docs/REMOTE_API.md, "On the road".
//
// It runs in the Cloudflare account of the user. The PC keeps one line open to it, the phone drops a sealed
// letter, the box hands it to the PC and brings the answer back. It cannot read a letter: phone and PC
// encrypt with a key that never comes here. Nothing is written to a log, and nothing is stored but what POST /device brings.
//
//   GET  /pc      WebSocket of the PC        message = id (16 bytes) + letter
//                                       text "ring a,b" = there is news of these kinds (v4.7.5), never what they
//                                       say; the box says "v2" at the start
//   GET  /phone   WebSocket of a phone      only says "ring", "pc:1" and "pc:0" (the PC's line is there or gone)
//   POST /call    letter of a phone          PC's answer = id (16 bytes) + 1 byte (0 = letter, 1 = wrong key) + letter
//   POST /device  an iPhone that wants Apple's push: {"id", "token", "texts": {kind: text}}, no texts = forget it
//   GET  /health  {"relay": 1, "version": n, "pc": true|false, "push": true|false}
//
// Push is off ("push": false) until the owner of the account adds the secrets APNS_KEY, APNS_KEY_ID and
// APNS_TEAM_ID to this Worker, by hand on Cloudflare's own page. Only the publisher of the iPhone app has them.
//
// Every request needs "Authorization: Bearer <access key>"; all others get an empty 404. The PC has a key of
// its own (ACCESS_PC), so a phone that was locked out cannot take the PC's place.
import { DurableObject } from "cloudflare:workers";

const VERSION = 2;
const MAX_CALL = 16 * 1024;          // letters of a phone are small
const MAX_ANSWER = 1000 * 1024;
const WAIT_MS = 20000;
const MAX_OPEN = 32;                 // calls that wait for the PC at the same time
const MAX_PHONES = 16;                // phones that listen; one more and the oldest has to go
const MAX_DEVICE = 4 * 1024;
const MAX_DEVICES = 8;
const TOPIC = "io.github.rheinwolf.steamidle.remote";
const HEADERS = { "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff" };

const say = (status, error) => Response.json({ error }, { status, headers: HEADERS });

async function allowed(request, keys) {
  const given = request.headers.get("Authorization") || "";
  if (!keys.every(Boolean) || !given.startsWith("Bearer ")) return false;
  const text = new TextEncoder();
  const [mine, ...good] = await Promise.all([given.slice(7), ...keys].map((v) => crypto.subtle.digest("SHA-256", text.encode(v))));
  return good.map((g) => crypto.subtle.timingSafeEqual(mine, g)).includes(true);
}

const base64url = (bytes) => btoa(String.fromCharCode(...bytes)).replaceAll("+", "-").replaceAll("/", "_").replace(/=+$/, "");
const canPush = (env) => Boolean(env.APNS_KEY && env.APNS_KEY_ID && env.APNS_TEAM_ID);

export default {
  async fetch(request, env) {
    const { pathname } = new URL(request.url);
    const known = { "/pc": "GET", "/phone": "GET", "/call": "POST", "/device": "POST", "/health": "GET" }[pathname];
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
    return this.ctx.getWebSockets("pc").find((ws) => ws.readyState === WebSocket.OPEN);
  }

  tell(word) {
    for (const ws of this.ctx.getWebSockets("phone")) {
      try {
        ws.send(word);
      } catch {}                       // it is just leaving
    }
  }

  async fetch(request) {
    const { pathname } = new URL(request.url);
    if (pathname === "/pc") return this.connect(request);
    if (pathname === "/phone") return this.listen(request);
    if (pathname === "/call") return this.call(request);
    if (pathname === "/device") return this.device(request);
    return Response.json({ relay: 1, version: VERSION, pc: Boolean(this.line()), push: canPush(this.env) }, { headers: HEADERS });
  }

  connect(request) {
    if ((request.headers.get("Upgrade") || "").toLowerCase() !== "websocket") return say(426, "websocket");
    for (const old of this.ctx.getWebSockets("pc")) old.close(4001, "replaced");
    const [client, server] = Object.values(new WebSocketPair());
    this.ctx.acceptWebSocket(server, ["pc"]);
    server.send("v" + VERSION);
    this.tell("pc:1");
    return new Response(null, { status: 101, webSocket: client });
  }

  // A phone that listens costs nothing while nothing happens: the object sleeps, the line stays.
  listen(request) {
    if ((request.headers.get("Upgrade") || "").toLowerCase() !== "websocket") return say(426, "websocket");
    const open = this.ctx.getWebSockets("phone").filter((ws) => ws.readyState === WebSocket.OPEN);
    const since = (ws) => ws.deserializeAttachment() || 0;
    open.sort((a, b) => since(a) - since(b));
    for (const old of open.slice(0, Math.max(0, open.length + 1 - MAX_PHONES))) old.close(4002, "too many");
    const [client, server] = Object.values(new WebSocketPair());
    this.ctx.acceptWebSocket(server, ["phone"]);
    server.serializeAttachment(Date.now());
    server.send(this.line() ? "pc:1" : "pc:0");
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

  webSocketMessage(line, message) {
    if (!this.ctx.getTags(line).includes("pc")) return;       // a phone has nothing to say here
    if (typeof message === "string" && /^ring( |$)/.test(message)) {
      this.tell("ring");
      return this.push(message.slice(5).split(","));
    }
    if (typeof message === "string" || message.byteLength < 17 || message.byteLength > MAX_ANSWER) return;
    const got = new Uint8Array(message);
    this.waiting.get(got.slice(0, 16).join())?.done(got);
  }

  // An iPhone sleeps and cannot listen, so Apple rings there. It says beforehand which kinds of news it wants
  // and with which words; the news themselves it fetches sealed, as always.
  async device(request) {
    if (!canPush(this.env)) return say(409, "no_push");
    const body = await request.text();
    let ask = null;
    try {
      ask = JSON.parse(body.length > MAX_DEVICE ? "" : body);
    } catch {}
    const { id, token, texts } = ask || {};
    if (!/^[0-9a-f]{64,200}$/.test(token) || !/^[-\w]{1,48}$/.test(id) || !texts || typeof texts !== "object") return say(400, "device");
    const words = Object.entries(texts).filter(([kind, text]) => /^[a-z_]{1,40}$/.test(kind) && typeof text === "string" && text);
    const name = "device:" + token;
    await this.ctx.storage.delete(name);
    if (words.length) {
      const all = [...(await this.ctx.storage.list({ prefix: "device:" }))].sort((a, b) => a[1].since - b[1].since);
      for (const [old] of all.slice(0, Math.max(0, all.length + 1 - MAX_DEVICES))) await this.ctx.storage.delete(old);
      await this.ctx.storage.put(name, { id, texts: Object.fromEntries(words), since: Date.now() });
    }
    return Response.json({ ok: true }, { headers: HEADERS });
  }

  // Apple wants the same pass for 20 to 60 minutes.
  async pass() {
    const { APNS_KEY, APNS_KEY_ID: kid, APNS_TEAM_ID: iss } = this.env;
    const now = Math.floor(Date.now() / 1000);
    const old = await this.ctx.storage.get("pass");
    if (old && old.kid === kid && now - old.iat < 45 * 60) return old.text;
    const pem = APNS_KEY.replace(/-----[^-]+-----|\s/g, "");
    const key = await crypto.subtle.importKey("pkcs8", Uint8Array.from(atob(pem), (c) => c.charCodeAt(0)),
      { name: "ECDSA", namedCurve: "P-256" }, false, ["sign"]);
    const utf8 = new TextEncoder();
    const head = [{ alg: "ES256", kid }, { iss, iat: now }].map((part) => base64url(utf8.encode(JSON.stringify(part)))).join(".");
    const sign = await crypto.subtle.sign({ name: "ECDSA", hash: "SHA-256" }, key, utf8.encode(head));
    const text = head + "." + base64url(new Uint8Array(sign));
    await this.ctx.storage.put("pass", { kid, iat: now, text });
    return text;
  }

  async push(kinds) {
    if (!canPush(this.env)) return;
    try {
      const devices = await this.ctx.storage.list({ prefix: "device:" });
      const wanted = [...devices].map(([name, { id, texts }]) => [name, id, kinds.map((kind) => texts[kind]).find(Boolean)]).filter((d) => d[2]);
      const pass = wanted.length && (await this.pass());
      await Promise.all(wanted.map(async ([name, id, body]) => {
        const answer = await fetch((this.env.APNS_HOST || "https://api.push.apple.com") + "/3/device/" + name.slice(7), {
          method: "POST",
          headers: { authorization: "bearer " + pass, "apns-topic": TOPIC, "apns-push-type": "alert",
            "apns-priority": "10", "apns-collapse-id": "news-" + id, "apns-expiration": String(Math.floor(Date.now() / 1000) + 86400) },
          // content-available wakes the app: it puts the real news in the place of this message
          body: JSON.stringify({ aps: { alert: { body }, sound: "default", "content-available": 1 }, pc: id }),
        });
        const reason = answer.ok ? "" : (await answer.json().catch(() => ({}))).reason;
        if (answer.status === 410 || reason === "BadDeviceToken") await this.ctx.storage.delete(name);  // app deleted
        if (reason === "ExpiredProviderToken" || reason === "InvalidProviderToken") await this.ctx.storage.delete("pass");
      }));
    } catch {}                         // a wrong key must not cut the PC's line
  }

  webSocketClose(line) {
    for (const call of this.waiting.values()) if (call.line === line) call.done(null);
    if (this.ctx.getTags(line).includes("pc") && !this.line()) this.tell("pc:0");
  }

  webSocketError(line) {
    this.webSocketClose(line);
  }
}

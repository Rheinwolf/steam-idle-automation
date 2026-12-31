// The user's own "letter box" for the phone remote (v2.1.6), see docs/REMOTE_API.md, "On the road".
//
// It runs in the Cloudflare account of the user. The PC keeps one line open to it, the phone drops a sealed
// letter, the box hands it to the PC and brings the answer back. It cannot read a letter: phone and PC
// encrypt with a key that never comes here. Nothing is written to a log, and nothing is stored but what POST /device
// brings and which phones may come in (names made of random digits, v2.5.7).
//
//   GET  /pc      WebSocket of the PC        message = id (16 bytes) + letter
//                                       text "ring a,b" = there is news of these kinds (v2.3.7), never what they
//                                       say; "ring a,b to n,m" = only for these phones; "phones {"ok": [names],
//                                       "out": [names]}" = who may come in; the box says "v4" at the start
//   GET  /phone   WebSocket of a phone      only says "ring", "pc:1" and "pc:0" (the PC's line is there or gone)
//   GET  /live    WebSocket of a phone that is being looked at (v3.7.1): message = tag (8 bytes) + letter, the answer
//                 is tag + 1 byte (0 = letter, 1 = wrong key, 2 = the PC is not there) + letter; also "pc:1", "pc:0".
//                 Twenty such messages count as one request, a letter to /call counts as a whole one
//   POST /call    letter of a phone          PC's answer = id (16 bytes) + 1 byte (0 = letter, 1 = wrong key) + letter
//   POST /device  an iPhone that wants Apple's push: {"id", "token", "texts": {kind: text}}, no texts = forget it
//   GET  /health  {"relay": 1, "version": n, "pc": true|false, "push": true|false}
//
// Push is off ("push": false) until the owner of the account adds the secrets APNS_KEY, APNS_KEY_ID and
// APNS_TEAM_ID to this Worker, by hand on Cloudflare's own page. Only the publisher of the iPhone app has them.
//
// Every request needs "Authorization: Bearer <access key>"; all others get an empty 404. The PC has a key of
// its own (ACCESS_PC), so a phone that was locked out cannot take the PC's place. A phone's key is 8 bytes of name
// and 24 bytes of proof that only the PC can make, so strangers are turned away without waking the box. The box then
// asks the PC's list: a phone that was signed off gets 410. ACCESS is the one key all phones shared up to v2.5.6.
import { DurableObject } from "cloudflare:workers";

const VERSION = 4;
const MAX_CALL = 16 * 1024;          // letters of a phone are small
const MAX_ANSWER = 1000 * 1024;
const WAIT_MS = 20000;
const MAX_OPEN = 32;                 // calls that wait for the PC at the same time
const MAX_PHONES = 32;                // phones that listen; one more and the oldest has to go
const MAX_LIVE = 32;                   // the same for phones that are being looked at
const MAX_DEVICE = 4 * 1024;
const MAX_DEVICES = 32;
const MAX_LIST = 80;                 // names in one list of the PC
const TOPIC = "io.github.rheinwolf.steamidle.remote";
const HEADERS = { "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff" };

const say = (status, error) => Response.json({ error }, { status, headers: HEADERS });

const utf8 = new TextEncoder();

async function same(a, b) {
  const [x, y] = await Promise.all([a, b].map((v) => crypto.subtle.digest("SHA-256", typeof v === "string" ? utf8.encode(v) : v)));
  return crypto.subtle.timingSafeEqual(x, y);
}

// "pc", "legacy" or the 16 hex digits of a phone; "" = a stranger
async function whoIs(request, env) {
  const given = request.headers.get("Authorization") || "";
  if (!env.ACCESS_PC || !env.ACCESS || !given.startsWith("Bearer ")) return "";
  const key = given.slice(7);
  if (await same(key, env.ACCESS_PC)) return "pc";
  if (await same(key, env.ACCESS)) return "legacy";
  if (!/^[-\w]{43}$/.test(key)) return "";
  const raw = Uint8Array.from(atob(key.replaceAll("-", "+").replaceAll("_", "/") + "="), (c) => c.charCodeAt(0));
  const pc = await crypto.subtle.importKey("raw", utf8.encode(env.ACCESS_PC), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const start = utf8.encode("sia-relay-phone-v2|");
  const text = new Uint8Array(start.length + 8);
  text.set(start);
  text.set(raw.subarray(0, 8), start.length);
  const proof = new Uint8Array(await crypto.subtle.sign("HMAC", pc, text)).slice(0, 24);
  if (!(await same(raw.slice(8), proof))) return "";
  return hex(raw.subarray(0, 8));
}

const base64url = (bytes) => btoa(String.fromCharCode(...bytes)).replaceAll("+", "-").replaceAll("/", "_").replace(/=+$/, "");
const hex = (bytes) => [...bytes].map((n) => n.toString(16).padStart(2, "0")).join("");
const canPush = (env) => Boolean(env.APNS_KEY && env.APNS_KEY_ID && env.APNS_TEAM_ID);

export default {
  async fetch(request, env) {
    const { pathname } = new URL(request.url);
    const known = { "/pc": "GET", "/phone": "GET", "/live": "GET", "/call": "POST", "/device": "POST", "/health": "GET" }[pathname];
    const who = known === request.method ? await whoIs(request, env) : "";
    if (!who || (pathname === "/pc" && who !== "pc")) return new Response(null, { status: 404, headers: HEADERS });
    if (pathname === "/call" && Number(request.headers.get("Content-Length") || 0) > MAX_CALL) return say(413, "too_large");
    const inside = new Request(request);
    inside.headers.set("X-Who", who);
    return env.BOX.get(env.BOX.idFromName("main")).fetch(inside);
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

  // Before the first list of the PC everybody with a valid key is right.
  async refuse(who) {
    if (who === "pc") return null;
    const list = await this.ctx.storage.get("phones");
    if (!list || list.ok.includes(who)) return null;
    return list.out.includes(who) ? say(410, "signed_out") : new Response(null, { status: 404, headers: HEADERS });
  }

  // {since, who} since v2.5.7, only the time before that
  about(ws) {
    const got = ws.deserializeAttachment();
    return got && typeof got === "object" ? got : { since: got || 0, who: "legacy" };
  }

  async list(text) {
    let got = null;
    try {
      got = JSON.parse(text);
    } catch {}
    const names = (part) => Array.isArray(got?.[part]) && got[part].length <= MAX_LIST
      && got[part].every((n) => /^([0-9a-f]{16}|legacy)$/.test(n));
    if (!names("ok") || !names("out")) return;
    const { ok, out } = got;
    await this.ctx.storage.put("phones", { ok, out });
    for (const ws of this.phones()) if (!ok.includes(this.about(ws).who)) ws.close(4003, "signed out");
    for (const [name, { who }] of await this.ctx.storage.list({ prefix: "device:" })) {
      if (!ok.includes(who || "legacy")) await this.ctx.storage.delete(name);     // Apple does not ring there any more
    }
  }

  phones() {
    return [...this.ctx.getWebSockets("phone"), ...this.ctx.getWebSockets("live")];
  }

  tell(word, to = null) {
    for (const ws of word === "ring" ? this.ctx.getWebSockets("phone") : this.phones()) {
      if (to && !to.includes(this.about(ws).who)) continue;
      try {
        ws.send(word);
      } catch {}                       // it is just leaving
    }
  }

  async fetch(request) {
    const { pathname } = new URL(request.url);
    const who = request.headers.get("X-Who");
    if (pathname === "/pc") return this.connect(request);
    const no = await this.refuse(who);
    if (no) return no;
    if (pathname === "/phone") return this.listen(request, who);
    if (pathname === "/live") return this.listen(request, who, "live", MAX_LIVE);
    if (pathname === "/call") return this.call(request);
    if (pathname === "/device") return this.device(request, who);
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
  listen(request, who, kind = "phone", most = MAX_PHONES) {
    if ((request.headers.get("Upgrade") || "").toLowerCase() !== "websocket") return say(426, "websocket");
    const open = this.ctx.getWebSockets(kind).filter((ws) => ws.readyState === WebSocket.OPEN);
    const since = (ws) => this.about(ws).since;
    open.sort((a, b) => since(a) - since(b));
    for (const old of open.slice(0, Math.max(0, open.length + 1 - most))) old.close(4002, "too many");
    const [client, server] = Object.values(new WebSocketPair());
    const name = hex(crypto.getRandomValues(new Uint8Array(8)));
    this.ctx.acceptWebSocket(server, [kind, "name:" + name]);
    server.serializeAttachment({ since: Date.now(), who, name });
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

  // A letter over an open line. Nothing waits here for the answer, so the object may sleep in between; the name of the
  // line travels in front of the letter and comes back with it.
  carry(ws, message) {
    if (typeof message === "string" || message.byteLength < 9 || message.byteLength > 8 + MAX_CALL) return;
    const letter = new Uint8Array(message);
    const frame = new Uint8Array(8 + letter.length);
    frame.set(this.about(ws).name.match(/../g).map((n) => parseInt(n, 16)));
    frame.set(letter, 8);
    try {
      this.line().send(frame);
    } catch {
      const no = new Uint8Array(9);
      no.set(letter.subarray(0, 8));
      no[8] = 2;
      ws.send(no);
    }
  }

  async webSocketMessage(line, message) {
    if (this.ctx.getTags(line).includes("live")) return this.carry(line, message);
    if (!this.ctx.getTags(line).includes("pc")) return;       // a phone has nothing to say here
    if (typeof message === "string" && message.startsWith("phones ")) return this.list(message.slice(7));
    if (typeof message === "string" && /^ring( |$)/.test(message)) {
      const [, kinds = "", , names] = message.split(" ");
      const to = names === undefined ? null : names.split(",");
      this.tell("ring", to);
      return this.push(kinds.split(","), to);
    }
    if (typeof message === "string" || message.byteLength < 17 || message.byteLength > MAX_ANSWER) return;
    const got = new Uint8Array(message);
    const call = this.waiting.get(got.slice(0, 16).join());
    if (call) return call.done(got);
    for (const ws of this.ctx.getWebSockets("name:" + hex(got.subarray(0, 8)))) {
      try {
        ws.send(got.slice(8));
      } catch {}                       // it is just leaving
    }
  }

  // An iPhone sleeps and cannot listen, so Apple rings there. It says beforehand which kinds of news it wants
  // and with which words; the news themselves it fetches sealed, as always.
  async device(request, who) {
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
      await this.ctx.storage.put(name, { id, texts: Object.fromEntries(words), since: Date.now(), who });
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
    const head = [{ alg: "ES256", kid }, { iss, iat: now }].map((part) => base64url(utf8.encode(JSON.stringify(part)))).join(".");
    const sign = await crypto.subtle.sign({ name: "ECDSA", hash: "SHA-256" }, key, utf8.encode(head));
    const text = head + "." + base64url(new Uint8Array(sign));
    await this.ctx.storage.put("pass", { kid, iat: now, text });
    return text;
  }

  async push(kinds, to = null) {
    if (!canPush(this.env)) return;
    try {
      const devices = await this.ctx.storage.list({ prefix: "device:" });
      const right = [...devices].filter(([, { who }]) => !to || to.includes(who || "legacy"));
      const wanted = right.map(([name, { id, texts }]) => [name, id, kinds.map((kind) => texts[kind]).find(Boolean)]).filter((d) => d[2]);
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

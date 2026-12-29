#!/usr/bin/env node
// Steam Idle Automation: the bridge inside the Claude plugin / Claude Desktop extension.
//
// Claude talks MCP to this script through stdin/stdout; the script passes every message on to the
// program running on this PC (http://127.0.0.1:<port>/mcp). It never starts the program and never
// keeps one of its files open, so updates of the program are not blocked by Claude.
//
// Port and key come from ai-connection.json, which the program writes for this user account when
// "Connect Claude" is used and removes when AI access is turned off. It is read again for every
// message: a new key or port needs no restart of Claude. Only Node's own modules are used.
"use strict";

const fs = require("node:fs");
const http = require("node:http");
const os = require("node:os");
const path = require("node:path");
const readline = require("node:readline");

const OFFLINE = JSON.parse(fs.readFileSync(path.join(__dirname, "offline.json"), "utf8"));
const CLIENT = "claude-plugin/" + OFFLINE.bridgeVersion;
const SERVICE = "SteamIdleAutomation";
const FILE = "ai-connection.json";
const META_VERSION = "io.modelcontextprotocol/protocolVersion";
const META_SERVER = "io.modelcontextprotocol/serverInfo";
const TIMEOUT_MS = 30000;
const LOOK_MS = 5000; // one look of check_connection and of the status line
const RETRY_MS = 1000;
const MAX_ANSWER = 64 * 1024 * 1024;

function dataFolder() {
  if (process.env.SIA_KEY_DIR) { // tests: only inside the temp folder
    try {
      const real = fs.realpathSync(process.env.SIA_KEY_DIR);
      if (real.startsWith(fs.realpathSync(os.tmpdir()) + path.sep)) return real;
    } catch { /* fall through */ }
  }
  const home = os.homedir();
  if (process.platform === "win32") {
    return path.join(process.env.LOCALAPPDATA || path.join(home, "AppData", "Local"), SERVICE);
  }
  if (process.platform === "darwin") return path.join(home, "Library", "Application Support", SERVICE);
  const xdg = (process.env.XDG_CONFIG_HOME || "").trim(); // a relative value does not count (XDG standard)
  return path.join(path.isAbsolute(xdg) ? xdg : path.join(home, ".config"), SERVICE);
}

/** {port, key} or null when the program has not opened the door (or closed it again). */
function connection() {
  try {
    const data = JSON.parse(fs.readFileSync(path.join(dataFolder(), FILE), "utf8"));
    const port = Number(data.port);
    if (data.format !== "sia-ai-connection" || !Number.isInteger(port) || port < 1024 || port > 65535) return null;
    if (typeof data.key !== "string" || !/^[\x21-\x7e]{8,200}$/.test(data.key)) return null;
    return { port, key: data.key };
  } catch {
    return null;
  }
}

function modernVersion(msg) {
  const meta = msg && msg.params && msg.params._meta;
  return meta && typeof meta === "object" && META_VERSION in meta ? String(meta[META_VERSION]) : null;
}

function headerText(value) {
  const plain = /^[\x20-\x7e]*$/.test(value) && value === value.trim() &&
    !(value.startsWith("=?base64?") && value.endsWith("?="));
  return plain ? value : "=?base64?" + Buffer.from(value, "utf8").toString("base64") + "?=";
}

function modernHeaders(msg) {
  const version = modernVersion(msg);
  if (version === null) return {};
  const method = String(msg.method || "");
  const out = { "MCP-Protocol-Version": headerText(version), "Mcp-Method": headerText(method) };
  const field = { "tools/call": "name", "prompts/get": "name", "resources/read": "uri" }[method];
  if (field) out["Mcp-Name"] = headerText(String(msg.params[field] || ""));
  return out;
}

/** Resolves to {status, answer}; answer is undefined when there is no JSON body. Rejects when nobody listens. */
function post(conn, msg) {
  const body = Buffer.from(JSON.stringify(msg), "utf8");
  return new Promise((resolve, reject) => {
    const req = http.request({
      host: "127.0.0.1", port: conn.port, path: "/mcp", method: "POST", timeout: TIMEOUT_MS, agent: false,
      headers: {
        "Content-Type": "application/json", "Accept": "application/json, text/event-stream",
        "Content-Length": body.length, "Authorization": "Bearer " + conn.key, "X-Sia-Client": CLIENT,
        ...modernHeaders(msg),
      },
    }, (res) => {
      const parts = [];
      let size = 0;
      res.on("data", (d) => {
        size += d.length;
        if (size > MAX_ANSWER) req.destroy(new Error("answer too large"));
        else parts.push(d);
      });
      res.on("error", reject);
      res.on("end", () => {
        let answer;
        try { answer = JSON.parse(Buffer.concat(parts).toString("utf8")); } catch { /* empty or no JSON */ }
        resolve({ status: res.statusCode, answer });
      });
    });
    req.on("timeout", () => req.destroy(new Error("timeout")));
    req.on("error", reject);
    req.end(body);
  });
}

/** Tools and the prompt of the bridge itself: they work even while the program is closed. */
const LOCAL_TOOLS = [
  {
    name: "about_program", title: "What is Steam Idle Automation?",
    description: "What the program Steam Idle Automation is, what it can do, what you may do with it and how the connection " +
      "works. Read this first if you do not know the program. Works even while the program is closed.",
    inputSchema: { type: "object", properties: {} },
    annotations: { readOnlyHint: true, openWorldHint: false },
  },
  {
    name: "check_connection", title: "Check the connection",
    description: "Looks for the Steam Idle Automation program on this PC and reports step by step what works and what does " +
      "not. Use it when a tool says the program is not reachable, after an update, or when the user asks to reload or " +
      "reconnect. Tell the user each step in their own language, in plain words.",
    inputSchema: {
      type: "object",
      properties: {
        wait_seconds: {
          type: "integer", minimum: 0, maximum: 45, default: 0,
          description: "Keep trying for up to this many seconds, for example while the user starts or updates the program.",
        },
      },
    },
    annotations: { readOnlyHint: true, openWorldHint: false },
  },
];
const LOCAL_PROMPTS = [{
  name: "sia-reload", title: "Reconnect Steam Idle Automation",
  description: "Pings the program and tells you, in your language, what works and what does not.",
}];
const RELOAD_TEXT = "Check the connection to the program Steam Idle Automation on my PC. Say in one short sentence that you are " +
  "looking, call check_connection, then tell me step by step in my language and in plain words what works and what does " +
  "not. If the program is not found, tell me what to click and call check_connection again with wait_seconds 30, " +
  "commenting on each try, at most three times. When it is connected, finish with a short overview from the answer.";
const LOCAL_HINT = " about_program explains the program and check_connection finds out why it does not answer; both work while " +
  "it is closed. If a tool reports that the program is not reachable, tell the user in their own language what is wrong and " +
  "what to do, never only the English message.";
const TELL_USER = " (Explain this to the user in their own language and in plain words, and offer to look again: check_connection.)";
const ADVICE = {
  connected: "Everything works.",
  not_found: "Nobody answers on this PC: the program is closed, is being updated or AI access is turned off in it. Ask the user " +
    "to start Steam Idle Automation (Settings -> AI assistants -> 'Allow AI assistants' must be on). Then look again; Claude " +
    "needs no restart.",
  not_connected: OFFLINE.notConnected,
  wrong_key: OFFLINE.wrongKey,
  busy: "The program is there but answers too slowly. Try again in a moment.",
  foreign: "Something answers at this address, but not as Steam Idle Automation does. Ask the user to change the port under " +
    "Settings -> AI assistants and to click 'Connect Claude' again.",
};

/** One look at the program: {result, steps, status}. Never rejects. */
async function look() {
  const conn = connection();
  const steps = [{ step: "connection set up in the program (Connect Claude)", ok: Boolean(conn) }];
  const done = (result, status) => ({ result, steps, status });
  if (!conn) return done("not_connected");
  let limit;
  try {
    const late = new Promise((_, reject) => { limit = setTimeout(() => reject(new Error("slow")), LOOK_MS); });
    const { status, answer } = await Promise.race([late, post(conn, {
      jsonrpc: "2.0", id: 1, method: "tools/call", params: { name: "get_status", arguments: {} },
    })]);
    steps.push({ step: "program answers", ok: true });
    if (status === 401 || status === 429) {
      steps.push({ step: "key accepted", ok: false });
      return done("wrong_key");
    }
    if (!answer || !answer.result) {
      steps.push({ step: "it is Steam Idle Automation", ok: false });
      return done("foreign");
    }
    steps.push({ step: "key accepted", ok: true });
    let all = {};
    if (!answer.result.isError) {
      try { all = JSON.parse(answer.result.content[0].text) || {}; } catch { /* no status */ }
    }
    steps.push({ step: "status may be read", ok: Object.keys(all).length > 0 });
    return done("connected", all);
  } catch (err) {
    const slow = err.message === "slow";
    steps.push({ step: "program answers", ok: false });
    return done(slow ? "busy" : "not_found");
  } finally {
    clearTimeout(limit);
  }
}

function overview(all) {
  const pick = (o, ...keys) => Object.fromEntries(keys.filter((k) => o && o[k] !== undefined).map((k) => [k, o[k]]));
  return {
    ...pick(all, "language", "program_version"),
    playtime: pick(all.playtime, "running", "standby", "active", "done", "total", "progress", "eta"),
    achievements: pick(all.achievements, "running", "standby", "active", "unlocked", "total"),
    free: pick(all.free, "running", "claimed_session", "waiting"),
  };
}

async function checkConnection(args) {
  const wait = Math.min(45, Math.max(0, Number(args.wait_seconds) || 0)) * 1000;
  const start = Date.now();
  let tries = 0;
  for (;;) {
    const { result, steps, status } = await look();
    tries += 1;
    if (result === "connected" || Date.now() - start + RETRY_MS > wait) {
      return {
        result, tries, seconds: Math.round((Date.now() - start) / 1000), steps, what_to_do: ADVICE[result],
        ...(status ? { overview: overview(status) } : {}),
        for_you: "Report these steps to the user in their own language, in plain words.",
      };
    }
    await new Promise((resolve) => setTimeout(resolve, RETRY_MS));
  }
}

/** Adds the bridge's own tools, prompt and hint to an answer, whether it comes from the program or from here. */
function withLocal(msg, answer) {
  const result = answer && answer.result;
  if (!result) return answer;
  if (msg.method === "tools/list" && Array.isArray(result.tools)) result.tools.push(...LOCAL_TOOLS);
  if (msg.method === "prompts/list" && Array.isArray(result.prompts)) result.prompts.push(...LOCAL_PROMPTS);
  if (typeof result.instructions === "string") result.instructions += LOCAL_HINT;
  return answer;
}

/** The answer when the message is for one of the bridge's own tools or its prompt, otherwise undefined. */
async function localAnswer(msg) {
  const params = msg.params || {};
  if (!("id" in msg)) return undefined;
  if (msg.method === "prompts/get" && params.name === LOCAL_PROMPTS[0].name) {
    return finish(msg, {
      description: LOCAL_PROMPTS[0].description,
      messages: [{ role: "user", content: { type: "text", text: RELOAD_TEXT } }],
    });
  }
  if (msg.method !== "tools/call") return undefined;
  if (params.name === "about_program") return finish(msg, { content: [{ type: "text", text: OFFLINE.about }] });
  if (params.name !== "check_connection") return undefined;
  const found = await checkConnection(params.arguments || {});
  return finish(msg, { content: [{ type: "text", text: JSON.stringify(found, null, 1) }], isError: false });
}

/** A result in the shape of the protocol version the message uses. */
function finish(msg, result) {
  const modern = modernVersion(msg) !== null || msg.method === "server/discover";
  return {
    jsonrpc: "2.0", id: msg.id,
    result: modern
      ? { ...result, resultType: "complete", ttlMs: 0, cacheScope: "private", _meta: { [META_SERVER]: OFFLINE.serverInfo } }
      : result,
  };
}

/** What Claude hears while the program is closed: the tools stay visible, calls explain what to do. */
function offlineAnswer(msg, text) {
  if (!("id" in msg) || !("method" in msg)) return null;
  const ok = (result) => finish(msg, result);
  switch (msg.method) {
    case "initialize": {
      const asked = String((msg.params || {}).protocolVersion || "");
      const version = OFFLINE.protocolVersions.includes(asked) ? asked : OFFLINE.protocolVersions[0];
      return ok({
        protocolVersion: version, capabilities: { tools: {}, resources: {}, prompts: {} },
        serverInfo: OFFLINE.serverInfo, instructions: OFFLINE.instructions,
      });
    }
    case "server/discover":
      return ok({
        supportedVersions: OFFLINE.modernVersions, capabilities: { tools: {}, resources: {}, prompts: {} },
        instructions: OFFLINE.instructions,
      });
    case "ping": return ok({});
    case "tools/list": return ok({ tools: [...OFFLINE.tools] });
    case "prompts/list": return ok({ prompts: [...OFFLINE.prompts] });
    case "resources/list": return ok({ resources: [] });
    case "resources/templates/list": return ok({ resourceTemplates: [] });
    case "tools/call": return ok({ content: [{ type: "text", text: text + TELL_USER }], isError: true });
    default: return { jsonrpc: "2.0", id: msg.id, error: { code: -32603, message: text } };
  }
}

async function handle(msg) {
  if (!msg || typeof msg !== "object" || Array.isArray(msg)) {
    return { jsonrpc: "2.0", id: null, error: { code: -32600, message: "invalid request" } };
  }
  const own = await localAnswer(msg);
  if (own) return own;
  return withLocal(msg, await fromProgram(msg));
}

async function fromProgram(msg) {
  const conn = connection();
  if (!conn) return offlineAnswer(msg, OFFLINE.notConnected);
  try {
    const { status, answer } = await post(conn, msg);
    if (answer && answer.jsonrpc === "2.0") return answer;
    if (status === 202) return null;
    if (status === 401 || status === 429) return offlineAnswer(msg, OFFLINE.wrongKey);
  } catch { /* nobody listens: the program is closed */ }
  return offlineAnswer(msg, OFFLINE.appOffline);
}

function send(answer) {
  if (answer) process.stdout.write(JSON.stringify(answer) + "\n");
}

/** One look for the status line of the Claude plugin (hooks/register.tsx), printed as one line of JSON.
 * Never fails and never starts the program: closed or being updated is an answer like any other. */
async function printStatus() {
  const locale = Intl.DateTimeFormat().resolvedOptions().locale; // for the words while the program is closed
  const say = (o) => process.stdout.write(JSON.stringify({ locale, ...o }) + "\n", () => process.exit(0));
  if (process.env.CLAUDE_CODE_REMOTE === "true") return say({ state: "cloud" }); // not the user's PC
  const { result, status } = await look();
  const state = { connected: "running", not_found: "closed", not_connected: "off", wrong_key: "key", busy: "busy", foreign: "closed" }[result];
  return say({ state, ...(status ? overview(status) : {}) });
}

function serve() {
  let open = 0;
  let ended = false;
  const done = () => { if (ended && open === 0) process.exit(0); };
  process.stdout.on("error", () => process.exit(0)); // Claude is gone

  readline.createInterface({ input: process.stdin, crlfDelay: Infinity })
    .on("line", (line) => {
      if (!line.trim()) return;
      let msg;
      try { msg = JSON.parse(line); } catch {
        send({ jsonrpc: "2.0", id: null, error: { code: -32700, message: "parse error" } });
        return;
      }
      open += 1;
      handle(msg).then(send).finally(() => { open -= 1; done(); });
    })
    .on("close", () => { ended = true; done(); });
}

if (process.argv.includes("--status")) printStatus();
else serve();

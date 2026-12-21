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
  return path.join(process.env.XDG_CONFIG_HOME || path.join(home, ".config"), SERVICE);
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

/** What Claude hears while the program is closed: the tools stay visible, calls explain what to do. */
function offlineAnswer(msg, text) {
  if (!("id" in msg) || !("method" in msg)) return null;
  const modern = modernVersion(msg) !== null || msg.method === "server/discover";
  const ok = (result) => ({
    jsonrpc: "2.0", id: msg.id,
    result: modern
      ? { ...result, resultType: "complete", ttlMs: 0, cacheScope: "private", _meta: { [META_SERVER]: OFFLINE.serverInfo } }
      : result,
  });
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
    case "tools/list": return ok({ tools: OFFLINE.tools });
    case "prompts/list": return ok({ prompts: OFFLINE.prompts });
    case "resources/list": return ok({ resources: [] });
    case "resources/templates/list": return ok({ resourceTemplates: [] });
    case "tools/call": return ok({ content: [{ type: "text", text }], isError: true });
    default: return { jsonrpc: "2.0", id: msg.id, error: { code: -32603, message: text } };
  }
}

async function handle(msg) {
  if (!msg || typeof msg !== "object" || Array.isArray(msg)) {
    return { jsonrpc: "2.0", id: null, error: { code: -32600, message: "invalid request" } };
  }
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

// The only part that knows the key and talks to the program (http://127.0.0.1, nowhere else).
// The browser stops this script whenever it likes, so everything worth keeping is in the storage.
import { badgeOf, cleanSettings, isNewer, parseCode } from "./lib/core.js";
import { DIALECTS } from "./lib/dialects.js";

const api = globalThis.browser ?? chrome;
const VERSION = api.runtime.getManifest().version;
const CLIENT = `${api.runtime.getURL("").startsWith("moz-") ? "firefox" : "chrome"}/${VERSION}`;
const ALARM = "look";

// Scripts in web pages must not even be able to read the key out of the storage (Chrome; Firefox has no such switch).
const locked = (async () => {
  try {
    await api.storage.local.setAccessLevel?.({ accessLevel: "TRUSTED_CONTEXTS" });
  } catch { /* an older browser: the key is still out of reach for web pages */ }
})();

const readLink = async () => (await api.storage.local.get("link")).link ?? null;
const readSettings = async () => cleanSettings((await api.storage.local.get("settings")).settings);

async function ask(what, body = {}, link = null) {
  link ??= await readLink();
  if (!link) return { ok: false, error: "not_linked" };
  try {
    const answer = await fetch(`http://127.0.0.1:${link.port}/browser/${what}`, {
      method: "POST", body: JSON.stringify(body), signal: AbortSignal.timeout(20_000),
      credentials: "omit", cache: "no-store", redirect: "error", referrerPolicy: "no-referrer",
      headers: { "Authorization": `Bearer ${link.key}`, "Content-Type": "application/json", "X-Sia-Client": CLIENT },
    });
    return await answer.json();
  } catch {
    return { ok: false, error: "offline" };
  }
}

async function paint(status) {
  const { badge } = await readSettings();
  await api.action.setBadgeBackgroundColor({ color: "#2e7d32" });
  await api.action.setBadgeText({ text: status?.ok ? badgeOf(status, badge) : "" });
}

/** The program keeps the extension's folder up to date. If it is newer than this script, take the new files, once. */
async function renew(version) {
  if (!isNewer(version, VERSION)) return;
  const { renewed } = await api.storage.local.get("renewed");
  if (renewed === version) return;
  await api.storage.local.set({ renewed: version });
  api.runtime.reload();
}

async function status() {
  const answer = await ask("status");
  await paint(answer);
  if (answer.ok) await renew(answer.version);
  return answer;
}

async function clock() {
  if (await readLink()) await api.alarms.create(ALARM, { periodInMinutes: 1, delayInMinutes: 0.5 });
  else await api.alarms.clear(ALARM);
}

async function connect(code) {
  const link = parseCode(code);
  if (!link) return { ok: false, error: "code" };
  const answer = await ask("hello", {}, link);
  if (!answer.ok) return answer;
  await api.storage.local.set({ link });
  await clock();
  await status();
  return answer;
}

async function disconnect() {
  await api.storage.local.remove(["link", "renewed"]);
  await clock();
  await paint(null);
  return { ok: true };
}

async function act(body) {
  const answer = await ask("action", body);
  if (answer.ok) await status();
  return answer;
}

const appids = (list) => (Array.isArray(list) ? list.filter((n) => Number.isSafeInteger(n) && n > 0).slice(0, 300) : []);

const isThing = (app, name) => Number.isSafeInteger(app) && app > 0 && typeof name === "string" && name.length > 0 && name.length <= 300;

/** What things are worth. All of it only reads. */
async function worth(message) {
  const settings = await readSettings();
  if (message.type === "thing") {
    return settings.market && isThing(message.app, message.name) ? ask("thing", { app: message.app, name: message.name }) : { ok: true, thing: null };
  }
  if (message.type === "cards") {
    const [appid] = appids([message.appid]);
    const work = ["read", "opened"].includes(message.work) ? message.work : "";
    return appid && settings.cards ? ask("cards", { appid, foil: message.foil === true, do: work }) : { ok: true, cards: null };
  }
  const things = (Array.isArray(message.things) ? message.things : []).filter((one) => Array.isArray(one) && one.length === 2 && isThing(...one)).slice(0, 100);
  const assets = (Array.isArray(message.assets) ? message.assets : []).filter((one) => /^\d{1,10}_\d{1,20}_\d{1,20}$/.test(one)).slice(0, 300);
  return ask("market", { things: settings.marketSigns ? things : [], assets: settings.marketSigns || settings.inventory ? assets : [], inventory: settings.inventory && message.inventory === true });
}

/** Scripts on Steam's pages may ask about games and what things cost or are worth, and start or stop a game. Nothing else. */
async function fromPage(message) {
  if (message.type === "games") {
    const settings = await readSettings();
    const list = appids(message.appids);
    return { ...(list.length ? await ask("games", { appids: list }) : { ok: true, games: {} }), settings, dialect: DIALECTS[settings.dialect] ?? null };
  }
  if (message.type === "price") {
    const [appid] = appids([message.appid]);
    return appid && (await readSettings()).price ? ask("price", { appid }) : { ok: true, price: null };
  }
  if (["market", "thing", "cards"].includes(message.type)) return worth(message);
  if (message.type === "game" && ["game_start", "game_stop"].includes(message.action)) {
    const [appid] = appids([message.appid]);
    return appid ? act({ action: message.action, appid }) : { ok: false, error: "failed" };
  }
  return { ok: false, error: "failed" };
}

async function fromOurPages(message) {
  switch (message.type) {
    case "connect": return connect(message.code);
    case "disconnect": return disconnect();
    case "linked": return { ok: true, linked: Boolean(await readLink()) };
    case "status": return status();
    case "act": return act({ action: message.action, ...(message.appid ? { appid: message.appid } : {}) });
    case "settings": return { ok: true, settings: await readSettings() };
    case "save":
      await api.storage.local.set({ settings: cleanSettings({ ...(await readSettings()), ...message.settings }) });
      if (await readLink()) await status();
      return { ok: true, settings: await readSettings() };
    default: return { ok: false, error: "failed" };
  }
}

api.runtime.onMessage.addListener((message, sender, answer) => {
  if (sender.id !== api.runtime.id || !message) return undefined;
  const ours = (sender.url ?? "").startsWith(api.runtime.getURL(""));
  (async () => {
    await locked;
    try {
      answer(await (ours ? fromOurPages(message) : fromPage(message)));
    } catch {
      answer({ ok: false, error: "failed" });
    }
  })();
  return true;
});

api.alarms.onAlarm.addListener(async ({ name }) => { if (name === ALARM) await status(); });
api.runtime.onStartup.addListener(clock);
api.runtime.onInstalled.addListener(clock);

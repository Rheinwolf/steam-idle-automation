import { errorText } from "../lib/core.js";
import { api, byId, language, send, t, translate, upright } from "../lib/page.js";

const number = (value) => new Intl.NumberFormat(language(), { maximumFractionDigits: 1 }).format(value);
let busy = false;

function say(error) {
  byId("note").hidden = !error;
  byId("note").textContent = error ? t(errorText(error)) : "";
}

function show(linked, status) {
  byId("door").hidden = linked;
  byId("disconnect").hidden = !linked;
  byId("inside").hidden = !linked || !status?.ok;
  byId("reload").hidden = byId("inside").hidden || !status.control;
  byId("version").textContent = status?.ok ? t("connected", status.version) : "";
  if (!status?.ok) return;
  const playtime = status.playtime;
  const eta = playtime.running && playtime.eta && playtime.eta !== "–" ? ` · ${t("eta")} ${upright(playtime.eta)}` : "";
  byId("line").textContent = (playtime.paused ? `${t("paused")} · ` : "") + `${upright(`${number(playtime.done ?? 0)} / ${number(playtime.total ?? 0)}`)}${eta}`;
  byId("bar").value = playtime.progress ?? 0;
  byId("start").hidden = byId("stop").hidden = !status.control;
  byId("start").disabled = busy || playtime.running;
  byId("stop").disabled = busy || !playtime.running;
  const rows = status.active.map((game) => {
    const row = document.createElement("li");
    const [name, hours, stop] = ["span", "small", "button"].map((tag) => document.createElement(tag));
    name.textContent = name.title = game.name;
    hours.textContent = upright(`${number(game.hours)}${game.target_hours > 0 ? ` / ${number(game.target_hours)}` : ""} h`);
    stop.type = "button";
    stop.textContent = t("stop");
    stop.setAttribute("aria-label", `${t("stop")}: ${game.name}`);
    stop.addEventListener("click", () => act("game_stop", game.appid));
    row.append(name, hours, ...(status.control && game.mode === "playtime" ? [stop] : []));
    return row;
  });
  if (!rows.length) {
    rows.push(document.createElement("li"));
    rows[0].textContent = t("none");
  }
  byId("games").replaceChildren(...rows);
}

async function look() {
  const { linked } = await send({ type: "linked" });
  const status = linked ? await send({ type: "status" }) : null;
  show(Boolean(linked), status);
  if (status) say(status.ok ? (status.control ? "" : "control_off") : status.error);
}

async function act(action, appid) {
  if (busy) return;
  busy = true;
  const answer = await send({ type: "act", action, appid });
  busy = false;
  await look();
  if (!answer.ok) say(answer.error);
}

byId("door").addEventListener("submit", async (event) => {
  event.preventDefault();
  // First, while the click still counts: Firefox lets the person decide about every site, 127.0.0.1 included.
  const manifest = api.runtime.getManifest();
  const origins = [...manifest.host_permissions, ...(manifest.background.scripts ? manifest.content_scripts.flatMap((s) => s.matches) : [])];
  const allowed = await api.permissions.request({ origins }).catch(() => false);
  if (!allowed) return say("allow");
  const answer = await send({ type: "connect", code: byId("code").value });
  if (!answer.ok) return say(answer.error);
  byId("code").value = "";
  return look();
});
byId("start").addEventListener("click", () => act("playtime_start"));
byId("stop").addEventListener("click", () => act("playtime_stop"));
byId("reload").addEventListener("click", () => act("library_reload"));
byId("disconnect").addEventListener("click", async () => { await send({ type: "disconnect" }); await look(); say(""); });
byId("settings").addEventListener("click", () => { api.runtime.openOptionsPage(); window.close(); });

translate((await send({ type: "settings" })).settings);
await look();
setInterval(() => { if (!busy && byId("door").hidden) look(); }, 5000);

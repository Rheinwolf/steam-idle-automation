// What the background, the small window and the settings page share. No browser API at the top level, so that
// it can be tested with Node.
import { DIALECTS } from "./dialects.js";

export const DEFAULTS = Object.freeze({
  store: true, community: true, lists: true,
  progress: true, achievements: true, button: true, free: true, price: true, priceOwned: false, priceNear: 5,
  market: true, marketSigns: true, marketAmount: "net", marketFrom: 0, inventory: true, cards: true,
  place: "page", signs: "all", hideDone: false, confirmStop: false, refresh: 15, badge: "running", dialect: "",
});

const CHOICES = { place: ["page", "right", "left"], signs: ["all", "open", "running"], badge: ["running", "open", "off"],
                  marketAmount: ["net", "price"], dialect: ["", ...Object.keys(DIALECTS)] };
export const REFRESH = { min: 5, max: 600 };
export const NEAR = { min: 0, max: 100 };
export const FROM = { min: 0, max: 1000 };

const whole = (value, { min, max }, best) => {
  const number = Math.round(Number(value ?? best));
  return Number.isFinite(number) ? Math.min(max, Math.max(min, number)) : best;
};

/** Whatever was stored, as complete settings that make sense. */
export function cleanSettings(raw) {
  const out = { ...DEFAULTS };
  for (const [key, best] of Object.entries(DEFAULTS)) {
    const value = raw?.[key];
    if (typeof best === "boolean" && typeof value === "boolean") out[key] = value;
    else if (CHOICES[key]?.includes(value)) out[key] = value;
  }
  out.refresh = whole(raw?.refresh, REFRESH, DEFAULTS.refresh);
  const from = Number(raw?.marketFrom ?? DEFAULTS.marketFrom);
  out.marketFrom = Number.isFinite(from) ? Math.min(FROM.max, Math.max(FROM.min, Math.round(from * 100) / 100)) : DEFAULTS.marketFrom;
  out.priceNear = whole(raw?.priceNear, NEAR, DEFAULTS.priceNear);
  return out;
}

/** "8767:siab_…" -> { port, key }, or null. */
export function parseCode(text) {
  const found = /^(\d{4,5}):(siab_[A-Za-z0-9_-]{16,64})$/.exec(String(text ?? "").replace(/\s+/g, ""));
  const port = Number(found?.[1]);
  return found && port >= 1024 && port <= 65535 ? { port, key: found[2] } : null;
}

/** Is "2.7.9" newer than "2.7.8"? */
export function isNewer(there, here) {
  const [a, b] = [there, here].map((v) => String(v ?? "").split(".").map(Number));
  if (a.length !== 3 || [...a, ...b].some((n) => !Number.isInteger(n))) return false;
  for (let i = 0; i < 3; i++) if (a[i] !== b[i]) return a[i] > (b[i] ?? 0);
  return false;
}

const ERRORS = { key: "e_key", locked: "e_locked", control_off: "e_control", excluded: "e_excluded", unknown_game: "e_unknown",
                 offline: "offline", not_linked: "not_linked", code: "e_code", allow: "e_allow" };

/** The name of the sentence that explains an error. */
export const errorText = (error) => ERRORS[error] ?? "e_failed";

/** The number on the icon: "" = none. */
export function badgeOf(status, wish) {
  const playtime = status?.playtime ?? {};
  const running = (status?.active ?? []).length;
  const number = wish === "running" ? running : wish === "open" ? Math.max(0, (playtime.total ?? 0) - (playtime.done ?? 0)) : 0;
  return number > 0 ? (number > 9999 ? `${Math.floor(number / 1000)}k` : String(number)) : "";
}

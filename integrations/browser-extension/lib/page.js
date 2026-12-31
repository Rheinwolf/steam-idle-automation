// Small helpers for the extension's own pages.
import { DIALECTS } from "./dialects.js";

export const api = globalThis.browser ?? chrome;
let dialect = null;             // no browser speaks one, so it is chosen in the settings
export const t = (key, ...more) => dialect?.texts[key]?.replace("$1", () => more[0] ?? "") ?? api.i18n.getMessage(key, more);
/** For numbers and dates. */
export const language = () => dialect?.of ?? api.i18n.getUILanguage();
/** Numbers and times stay in their order inside a sentence that runs from right to left. */
export const upright = (text) => `\u2066${text}\u2069`;
export const byId = (id) => document.getElementById(id);
export const send = async (message) => {
  try {
    return await api.runtime.sendMessage(message) ?? { ok: false, error: "failed" };
  } catch {
    return { ok: false, error: "failed" };
  }
};

export function translate(settings) {
  dialect = DIALECTS[settings?.dialect] ?? null;
  document.documentElement.lang = settings?.dialect || api.i18n.getUILanguage();
  document.documentElement.dir = dialect ? "ltr" : t("dir");
  for (const node of document.querySelectorAll("[data-t]")) node.textContent = t(node.dataset.t);
}

// Small helpers for the extension's own pages.
export const api = globalThis.browser ?? chrome;
export const t = (key, ...more) => api.i18n.getMessage(key, more);
export const byId = (id) => document.getElementById(id);
export const send = async (message) => {
  try {
    return await api.runtime.sendMessage(message) ?? { ok: false, error: "failed" };
  } catch {
    return { ok: false, error: "failed" };
  }
};

export function translate() {
  document.documentElement.lang = api.i18n.getUILanguage();
  document.documentElement.dir = t("@@bidi_dir");
  for (const node of document.querySelectorAll("[data-t]")) node.textContent = t(node.dataset.t);
}

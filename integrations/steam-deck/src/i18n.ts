// 22 languages, like the PC programs. The language follows Steam unless the user picks one.
import texts from "./texts.json";

type Table = Record<string, string>;
export type Key = keyof (typeof texts)["en"];
const TABLES = texts as Record<string, Table>;

const STEAM_NAMES: Record<string, string> = {
  english: "en", german: "de", french: "fr", spanish: "es", latam: "es", italian: "it", brazilian: "pt-BR",
  portuguese: "pt-BR", dutch: "nl", polish: "pl", russian: "ru", ukrainian: "uk", turkish: "tr", japanese: "ja",
  schinese: "zh-CN", tchinese: "zh-TW", koreana: "ko", korean: "ko", arabic: "ar",
  indonesian: "id", vietnamese: "vi", thai: "th",
};
export const LANGUAGE_NAMES: Record<string, string> = {
  en: "English", de: "Deutsch", fr: "Français", es: "Español", it: "Italiano", "pt-BR": "Português (Brasil)",
  nl: "Nederlands", pl: "Polski", ru: "Русский", uk: "Українська", tr: "Türkçe", ja: "日本語", "zh-CN": "简体中文",
  "zh-TW": "繁體中文", ko: "한국어", ar: "العربية", hi: "हिन्दी",
  id: "Bahasa Indonesia", vi: "Tiếng Việt", th: "ไทย", bn: "বাংলা", ur: "اردو",
};

/** "german", "de-DE", "pt_BR" … -> one of the 22 codes, "" when unknown. */
export function languageCode(raw: unknown): string {
  const name = String(raw ?? "").trim().toLowerCase().replace("_", "-");
  if (STEAM_NAMES[name]) return STEAM_NAMES[name];
  const exact = Object.keys(TABLES).find((code) => code.toLowerCase() === name);
  if (exact) return exact;
  const [base] = name.split("-");
  if (base === "zh") return /hant|tw|hk|mo/.test(name) ? "zh-TW" : "zh-CN";
  if (base === "pt") return "pt-BR";
  return TABLES[base] ? base : "";
}

let steamLanguage = "en";
let chosen = "auto";

export async function readSteamLanguage(): Promise<void> {
  const steam = window as unknown as {
    SteamClient?: { Settings?: { GetCurrentLanguage?: () => Promise<string> } };
    LocalizationManager?: { m_rgLocalesToUse?: string[] };
  };
  let code = "";
  try {
    code = languageCode(await steam.SteamClient?.Settings?.GetCurrentLanguage?.());
  } catch {
    // an internal function of Steam: the next source answers
  }
  steamLanguage = code || languageCode(steam.LocalizationManager?.m_rgLocalesToUse?.[0]) || languageCode(navigator.language) || "en";
}

export function setLanguage(code: string): void {
  chosen = code;
}

export function language(): string {
  return chosen !== "auto" && TABLES[chosen] ? chosen : steamLanguage;
}

export function t(key: Key, values: Record<string, string | number> = {}): string {
  const text = TABLES[language()]?.[key] ?? TABLES.en[key] ?? key;
  return text.replace(/\{(\w+)\}/g, (all, name) => (name in values ? String(values[name]) : all));
}

export function number(value: number, digits = 0): string {
  return value.toLocaleString(language(), { minimumFractionDigits: digits, maximumFractionDigits: digits });
}

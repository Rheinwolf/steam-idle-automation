// 41 languages, like the PC programs. The language follows Steam unless the user picks one.
import texts from "./texts.json";

type Table = Record<string, string>;
export type Key = keyof (typeof texts)["en"];
const TABLES = texts as Record<string, Table>;

const STEAM_NAMES: Record<string, string> = {
  english: "en", german: "de", french: "fr", spanish: "es", latam: "es-419", italian: "it", brazilian: "pt-BR",
  portuguese: "pt-PT", dutch: "nl", polish: "pl", russian: "ru", ukrainian: "uk", turkish: "tr", japanese: "ja",
  schinese: "zh-CN", tchinese: "zh-TW", koreana: "ko", korean: "ko", arabic: "ar",
  indonesian: "id", vietnamese: "vi", thai: "th", irish: "ga", estonian: "et", latvian: "lv", slovenian: "sl", lithuanian: "lt", slovak: "sk", croatian: "hr", norwegian: "nb", finnish: "fi", danish: "da", bulgarian: "bg", greek: "el", swedish: "sv", romanian: "ro", hungarian: "hu", czech: "cs", malay: "ms",
};
export const LANGUAGE_NAMES: Record<string, string> = {
  en: "English", de: "Deutsch", fr: "Français", es: "Español", it: "Italiano", "pt-BR": "Português (Brasil)",
  nl: "Nederlands", pl: "Polski", ru: "Русский", uk: "Українська", tr: "Türkçe", ja: "日本語", "zh-CN": "简体中文",
  "zh-TW": "繁體中文", ko: "한국어", ar: "العربية", hi: "हिन्दी",
  id: "Bahasa Indonesia", vi: "Tiếng Việt", th: "ไทย", bn: "বাংলা", ur: "اردو", "es-419": "Español (Latinoamérica)", "pt-PT": "Português (Portugal)", ms: "Bahasa Melayu", cs: "Čeština", hu: "Magyar", ro: "Română", sv: "Svenska", el: "Ελληνικά", bg: "Български", da: "Dansk", fi: "Suomi", nb: "Norsk bokmål", hr: "Hrvatski", sk: "Slovenčina", lt: "Lietuvių", sl: "Slovenščina", lv: "Latviešu", et: "Eesti", ga: "Gaeilge",
  // dialects (DIALECT_OF) stand behind all languages, and only a click brings them up
  bar: "Dialekt: Boarisch", nds: "Dialekt: Plattdüütsch", gsw: "Dialekt: Schwyzerdütsch",
};

/** Where Portuguese is the one of Portugal. */
const PORTUGAL = new Set(["ao", "ch", "cv", "fr", "gq", "gw", "lu", "mo", "mz", "pt", "st", "tl"]);

/** Where Spanish is the one of Latin America. */
const LATIN = new Set(["419", "ar", "bo", "br", "bz", "cl", "co", "cr", "cu", "do", "ec", "gt", "hn", "mx", "ni", "pa", "pe", "pr", "py", "sv", "us", "uy", "ve"]);

/** How a dialect writes its numbers. */
const DIALECT_OF: Record<string, string> = { bar: "de", nds: "de", gsw: "de" };

/** "german", "de-DE", "pt_BR" … -> one of our codes, "" when unknown. Never a dialect: nobody gets one without asking. */
export function languageCode(raw: unknown): string {
  const name = String(raw ?? "").trim().toLowerCase().replace("_", "-");
  if (STEAM_NAMES[name]) return STEAM_NAMES[name];
  const exact = Object.keys(TABLES).find((code) => code.toLowerCase() === name && !DIALECT_OF[code]);
  if (exact) return exact;
  const [base] = name.split("-");
  if (base === "zh") return /hant|tw|hk|mo/.test(name) ? "zh-TW" : "zh-CN";
  if (base === "pt") return name.split("-").slice(1).some((part) => PORTUGAL.has(part)) ? "pt-PT" : "pt-BR";
  if (base === "es") return name.split("-").some((part) => LATIN.has(part)) ? "es-419" : "es";
  return DIALECT_OF[base] ?? (TABLES[base] ? base : "");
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
  return value.toLocaleString(DIALECT_OF[language()] ?? language(), { minimumFractionDigits: digits, maximumFractionDigits: digits });
}

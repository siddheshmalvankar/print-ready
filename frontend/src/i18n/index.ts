import en from "./locales/en.json";
import hi from "./locales/hi.json";
import kn from "./locales/kn.json";
import mr from "./locales/mr.json";
import ta from "./locales/ta.json";
import te from "./locales/te.json";

export type Locale = "en" | "mr" | "hi" | "ta" | "te" | "kn";

const dictionaries: Record<Locale, Record<string, string>> = { en, mr, hi, ta, te, kn };

export function t(locale: Locale, key: string): string {
  return dictionaries[locale]?.[key] ?? dictionaries.en[key] ?? key;
}

export const languageOptions = [
  { code: "en", name: "English" },
  { code: "mr", name: "मराठी" },
  { code: "hi", name: "हिन्दी" },
  { code: "ta", name: "தமிழ்" },
  { code: "te", name: "తెలుగు" },
  { code: "kn", name: "ಕನ್ನಡ" }
] as const;


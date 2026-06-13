import { create } from "zustand";
import type { Locale } from "../i18n";

interface AppState {
  locale: Locale;
  recentSearches: string[];
  setLocale: (locale: Locale) => void;
  addRecentSearch: (query: string) => void;
}

export const useAppStore = create<AppState>((set) => ({
  locale: "en",
  recentSearches: [],
  setLocale: (locale) => set({ locale }),
  addRecentSearch: (query) =>
    set((state) => ({
      recentSearches: [query, ...state.recentSearches.filter((item) => item !== query)].slice(0, 5)
    }))
}));


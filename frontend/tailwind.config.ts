import type { Config } from "tailwindcss";

export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#202124",
        saffron: "#F59E0B",
        leaf: "#0F8B62",
        rose: "#D9466A",
        sky: "#2563EB"
      },
      fontFamily: {
        sans: ["Inter", "Noto Sans Devanagari", "Noto Sans Tamil", "Noto Sans Telugu", "Noto Sans Kannada", "system-ui", "sans-serif"]
      }
    }
  },
  plugins: []
} satisfies Config;


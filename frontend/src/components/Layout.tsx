import { Link, Outlet } from "react-router-dom";
import { Search, ShoppingBag, LifeBuoy } from "lucide-react";
import { languageOptions, t, type Locale } from "../i18n";
import { useAppStore } from "../store/appStore";

export function Layout() {
  const { locale, setLocale } = useAppStore();
  return (
    <div className="min-h-screen bg-[#fffdf8] text-ink">
      <header className="sticky top-0 z-20 border-b border-neutral-200 bg-white/95 backdrop-blur">
        <div className="container-page flex min-h-16 flex-wrap items-center gap-3 py-3">
          <Link className="text-xl font-bold text-leaf" to="/">
            {t(locale, "nav.logo")}
          </Link>
          <label className="relative min-w-[180px] flex-1">
            <Search className="pointer-events-none absolute left-3 top-1/2 h-5 w-5 -translate-y-1/2 text-neutral-500" />
            <span className="sr-only">{t(locale, "nav.search")}</span>
            <input
              className="h-11 w-full rounded-md border border-neutral-300 bg-white pl-10 pr-3 text-base"
              placeholder={t(locale, "nav.search")}
            />
          </label>
          <select
            className="h-11 rounded-md border border-neutral-300 bg-white px-3 text-base"
            value={locale}
            onChange={(event) => setLocale(event.target.value as Locale)}
            aria-label="Language"
          >
            {languageOptions.map((language) => (
              <option key={language.code} value={language.code}>
                {language.name}
              </option>
            ))}
          </select>
          <Link className="inline-flex h-11 items-center gap-2 rounded-md px-3 font-medium hover:bg-neutral-100" to="/orders">
            <ShoppingBag className="h-5 w-5" />
            {t(locale, "nav.myOrders")}
          </Link>
          <Link className="inline-flex h-11 items-center gap-2 rounded-md px-3 font-medium hover:bg-neutral-100" to="/contact">
            <LifeBuoy className="h-5 w-5" />
            {t(locale, "nav.support")}
          </Link>
        </div>
      </header>
      <main>
        <Outlet />
      </main>
      <footer className="mt-16 border-t border-neutral-200 bg-white">
        <div className="container-page grid gap-6 py-10 sm:grid-cols-2 lg:grid-cols-4">
          <FooterGroup title="Languages" items={["English", "Marathi", "Hindi", "Tamil", "Telugu", "Kannada"]} />
          <FooterGroup title="Categories" items={["Invitations", "Educational Printables", "Festival Cards", "Worksheets"]} />
          <FooterGroup title="Company" items={["Contact", "FAQ", "Admin", "Newsletter"]} />
          <FooterGroup title="Policies" items={["Privacy Policy", "Terms", "Refund Policy"]} />
        </div>
      </footer>
    </div>
  );
}

function FooterGroup({ title, items }: { title: string; items: string[] }) {
  return (
    <section>
      <h2 className="mb-3 text-sm font-bold uppercase tracking-wide text-neutral-600">{title}</h2>
      <ul className="space-y-2">
        {items.map((item) => (
          <li key={item}>
            <a className="text-neutral-700 hover:text-leaf" href="#">
              {item}
            </a>
          </li>
        ))}
      </ul>
    </section>
  );
}


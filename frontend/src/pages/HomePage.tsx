import { ArrowRight, CheckCircle2, ShieldCheck, Zap } from "lucide-react";
import { Link } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { api } from "../services/api";
import { useAppStore } from "../store/appStore";
import { t } from "../i18n";
import { ProductCard } from "../components/ProductCard";
import type React from "react";

const categories = [
  "House Warming",
  "Birthday",
  "Baby Shower",
  "Naming Ceremony",
  "Satyanarayan Pooja",
  "Engagement",
  "Wedding Save The Date",
  "Festival Invitations",
  "Alphabet Tracing",
  "Number Tracing",
  "Barakhadi Worksheets",
  "Hindi Swar Worksheets",
  "Hindi Vyanjan Worksheets",
  "Essay Writing Sheets",
  "Multiplication Charts",
  "Flash Cards",
  "Coloring Sheets",
  "School Activity Sheets"
];

export function HomePage() {
  const locale = useAppStore((state) => state.locale);
  const { data: products = [] } = useQuery({
    queryKey: ["products", locale],
    queryFn: () => api.listProducts(new URLSearchParams({ language: locale }))
  });

  return (
    <>
      <section className="bg-white">
        <div className="container-page grid gap-8 py-10 lg:grid-cols-[1.05fr_0.95fr] lg:py-16">
          <div className="flex flex-col justify-center">
            <h1 className="max-w-3xl text-4xl font-black leading-tight text-ink sm:text-5xl">
              {t(locale, "home.heroTitle")}
            </h1>
            <p className="mt-5 max-w-2xl text-lg leading-8 text-neutral-700">{t(locale, "home.heroCopy")}</p>
            <div className="mt-7 flex flex-wrap gap-3">
              <Link className="inline-flex h-12 items-center gap-2 rounded-md bg-leaf px-5 text-lg font-bold text-white" to="/products">
                {t(locale, "home.start")}
                <ArrowRight className="h-5 w-5" />
              </Link>
              <Link className="inline-flex h-12 items-center rounded-md border border-neutral-300 px-5 text-lg font-bold" to="/orders">
                {t(locale, "nav.myOrders")}
              </Link>
            </div>
            <div className="mt-8 grid gap-3 sm:grid-cols-3">
              <TrustItem icon={<ShieldCheck />} label="Secure Razorpay" />
              <TrustItem icon={<Zap />} label="Instant Download" />
              <TrustItem icon={<CheckCircle2 />} label="Curated Templates" />
            </div>
          </div>
          <div className="grid grid-cols-2 gap-3 rounded-md bg-amber-50 p-3">
            {["गृहप्रवेश", "Birthday", "बाराखडी", "पूजा"].map((item, index) => (
              <div key={item} className={`min-h-40 rounded-md bg-white p-5 shadow-sm ${index === 1 ? "mt-8" : ""}`}>
                <p className="text-sm font-bold uppercase text-neutral-500">Print-ready</p>
                <p className="mt-6 text-3xl font-black text-leaf">{item}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section className="container-page py-10">
        <h2 className="text-2xl font-black">{t(locale, "home.categories")}</h2>
        <div className="mt-5 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
          {categories.map((category) => (
            <Link key={category} className="rounded-md border border-neutral-200 bg-white p-5 text-lg font-bold shadow-sm hover:border-leaf" to="/products">
              {category}
            </Link>
          ))}
        </div>
      </section>

      <section className="container-page py-10">
        <div className="flex items-end justify-between gap-4">
          <h2 className="text-2xl font-black">{t(locale, "home.trending")}</h2>
          <Link className="font-bold text-leaf" to="/products">
            View all
          </Link>
        </div>
        <div className="mt-5 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
          {products.slice(0, 6).map((product) => (
            <ProductCard key={product.id} product={product} locale={locale} />
          ))}
        </div>
      </section>
    </>
  );
}

function TrustItem({ icon, label }: { icon: React.ReactNode; label: string }) {
  return (
    <div className="flex items-center gap-2 rounded-md border border-neutral-200 bg-white p-3 text-sm font-bold">
      <span className="text-leaf [&>svg]:h-5 [&>svg]:w-5">{icon}</span>
      {label}
    </div>
  );
}

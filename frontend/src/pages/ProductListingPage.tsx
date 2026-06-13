import { useQuery } from "@tanstack/react-query";
import { api } from "../services/api";
import { ProductCard } from "../components/ProductCard";
import { languageOptions } from "../i18n";
import { useAppStore } from "../store/appStore";

export function ProductListingPage() {
  const { locale, setLocale } = useAppStore();
  const { data: products = [], isLoading } = useQuery({
    queryKey: ["products", locale],
    queryFn: () => api.listProducts(new URLSearchParams({ language: locale }))
  });

  return (
    <section className="container-page py-8">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <h1 className="text-3xl font-black">Templates</h1>
          <p className="mt-2 text-neutral-700">Browse curated printable templates by language, category, and price.</p>
        </div>
        <select className="h-11 rounded-md border border-neutral-300 bg-white px-3" value={locale} onChange={(event) => setLocale(event.target.value as typeof locale)}>
          {languageOptions.map((language) => (
            <option key={language.code} value={language.code}>
              {language.name}
            </option>
          ))}
        </select>
      </div>
      {isLoading ? (
        <p className="py-10">Loading...</p>
      ) : (
        <div className="mt-6 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
          {products.map((product) => (
            <ProductCard key={product.id} product={product} locale={locale} />
          ))}
        </div>
      )}
    </section>
  );
}


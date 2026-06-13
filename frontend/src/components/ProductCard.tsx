import { Eye, Heart, Star } from "lucide-react";
import { Link } from "react-router-dom";
import type { Product } from "../types/catalog";
import { t, type Locale } from "../i18n";

export function ProductCard({ product, locale }: { product: Product; locale: Locale }) {
  const title = product.title[locale] ?? product.title.en;
  return (
    <article className="overflow-hidden rounded-md border border-neutral-200 bg-white shadow-sm">
      <div className="relative aspect-[4/3] bg-gradient-to-br from-amber-100 via-white to-rose-100">
        <img className="h-full w-full object-cover" src={product.preview_image} alt={title} loading="lazy" />
        <span className="absolute left-3 top-3 rounded bg-white/95 px-2 py-1 text-xs font-bold uppercase text-leaf">
          {product.language_codes.join(", ")}
        </span>
        <span className="absolute inset-x-6 top-1/2 -rotate-12 text-center text-2xl font-black text-neutral-400/50">
          PrintReady Preview
        </span>
      </div>
      <div className="space-y-3 p-4">
        <div>
          <p className="text-xs font-bold uppercase text-neutral-500">{product.category_id.replaceAll("-", " ")}</p>
          <h3 className="mt-1 min-h-12 text-lg font-bold">{title}</h3>
        </div>
        <div className="flex items-center justify-between">
          <span className="text-xl font-black">₹{Math.round(product.price.amount / 100)}</span>
          <span className="inline-flex items-center gap-1 text-sm font-semibold text-neutral-700">
            <Star className="h-4 w-4 fill-saffron text-saffron" />
            {product.rating.toFixed(1)}
          </span>
        </div>
        <div className="grid grid-cols-[1fr_auto_auto] gap-2">
          <Link className="inline-flex h-11 items-center justify-center rounded-md bg-leaf px-4 font-bold text-white" to={`/products/${product.slug}`}>
            {t(locale, "product.customize")}
          </Link>
          <button className="inline-flex h-11 w-11 items-center justify-center rounded-md border border-neutral-300" aria-label={t(locale, "product.quickPreview")}>
            <Eye className="h-5 w-5" />
          </button>
          <button className="inline-flex h-11 w-11 items-center justify-center rounded-md border border-neutral-300" aria-label="Wishlist">
            <Heart className="h-5 w-5" />
          </button>
        </div>
      </div>
    </article>
  );
}


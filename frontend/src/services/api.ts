import type { Product } from "../types/catalog";
import { localProducts } from "./localCatalog";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    headers: { "Content-Type": "application/json", ...(init?.headers ?? {}) },
    ...init
  });
  if (!response.ok) {
    throw new Error(await response.text());
  }
  return response.json() as Promise<T>;
}

export const api = {
  listProducts: async (params: URLSearchParams) => {
    try {
      return await request<Product[]>(`/api/v1/products?${params.toString()}`);
    } catch {
      const language = params.get("language");
      const categoryId = params.get("category_id");
      return localProducts.filter((product) => {
        const matchesLanguage = !language || product.language_codes.includes(language);
        const matchesCategory = !categoryId || product.category_id === categoryId;
        return matchesLanguage && matchesCategory;
      });
    }
  },
  getProduct: async (slug: string) => {
    try {
      return await request<Product>(`/api/v1/products/${slug}`);
    } catch {
      const product = localProducts.find((item) => item.slug === slug);
      if (!product) throw new Error("product_not_found");
      return product;
    }
  },
  search: async (body: unknown) => {
    try {
      return await request<{ items: Product[]; suggestions: string[] }>("/api/v1/search", {
      method: "POST",
      body: JSON.stringify(body)
      });
    } catch {
      const query = parseQuery(body);
      const items = localProducts.filter((product) => product.search_keywords.join(" ").includes(query));
      return { items, suggestions: items.slice(0, 6).map((product) => product.title.en) };
    }
  },
  createCheckout: async (body: unknown) => {
    try {
      return await request<{ order_id: string; razorpay_order_id: string; amount: { currency: string; amount: number }; key_id?: string }>(
        "/api/v1/checkout/create",
        { method: "POST", body: JSON.stringify(body) }
      );
    } catch {
      return {
        order_id: `local_${Date.now()}`,
        razorpay_order_id: "local_preview_order",
        amount: { currency: "INR", amount: 0 },
        key_id: undefined
      };
    }
  }
};

function parseQuery(body: unknown): string {
  if (typeof body === "object" && body !== null && "query" in body) {
    return String((body as { query?: unknown }).query ?? "").toLowerCase();
  }
  return "";
}

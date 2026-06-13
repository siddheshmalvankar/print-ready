export interface Money {
  currency: string;
  amount: number;
}

export interface LocalizedText {
  en: string;
  mr?: string;
  hi?: string;
  ta?: string;
  te?: string;
  kn?: string;
}

export interface Product {
  id: string;
  slug: string;
  title: LocalizedText;
  description: LocalizedText;
  language_codes: string[];
  category_id: string;
  template_ids: string[];
  preview_image: string;
  price: Money;
  rating: number;
  review_count: number;
  sales_count: number;
  status: "draft" | "published" | "archived";
  search_keywords: string[];
}


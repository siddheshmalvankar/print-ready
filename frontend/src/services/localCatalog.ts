import type { Product } from "../types/catalog";

const invitationCategories = [
  ["house-warming-invitation", "House Warming", "invitations-house-warming", ["mr", "hi", "en"]],
  ["birthday-invitation", "Birthday", "invitations-birthday", ["en", "hi", "mr", "ta", "te", "kn"]],
  ["baby-shower-invitation", "Baby Shower", "invitations-baby-shower", ["mr", "hi", "en"]],
  ["naming-ceremony-invitation", "Naming Ceremony", "invitations-naming-ceremony", ["mr", "hi", "en", "ta", "te", "kn"]],
  ["satyanarayan-pooja-invitation", "Satyanarayan Pooja", "invitations-satyanarayan-pooja", ["mr", "hi", "en"]],
  ["engagement-invitation", "Engagement", "invitations-engagement", ["en", "hi", "mr", "ta", "te", "kn"]],
  ["wedding-save-the-date", "Wedding Save The Date", "invitations-wedding-save-the-date", ["en", "hi", "mr", "ta", "te", "kn"]],
  ["festival-invitation", "Festival Invitation", "invitations-festival", ["mr", "hi", "en", "ta", "te", "kn"]]
] as const;

const educationCategories = [
  ["alphabet-tracing-worksheet", "Alphabet Tracing", "education-alphabet-tracing", ["en"]],
  ["number-tracing-worksheet", "Number Tracing", "education-number-tracing", ["en", "hi", "mr"]],
  ["barakhadi-worksheet", "Barakhadi Worksheet", "education-barakhadi", ["mr"]],
  ["hindi-swar-worksheet", "Hindi Swar Worksheet", "education-hindi-swar", ["hi"]],
  ["hindi-vyanjan-worksheet", "Hindi Vyanjan Worksheet", "education-hindi-vyanjan", ["hi"]],
  ["essay-writing-sheet", "Essay Writing Sheet", "education-essay-writing", ["en", "hi", "mr"]],
  ["multiplication-chart", "Multiplication Chart", "education-multiplication-charts", ["en", "hi", "mr", "ta", "te", "kn"]],
  ["flash-cards", "Flash Cards", "education-flash-cards", ["en", "hi", "mr", "ta", "te", "kn"]],
  ["coloring-sheet", "Coloring Sheet", "education-coloring-sheets", ["en", "hi", "mr"]],
  ["school-activity-sheet", "School Activity Sheet", "education-school-activity", ["en", "hi", "mr"]]
] as const;

const invitationVariants = ["classic", "modern", "premium"] as const;
const educationVariants = ["practice", "classroom", "bold"] as const;

const imagePool = [
  "https://images.unsplash.com/photo-1604014238170-4def1e4e6fcf?auto=format&fit=crop&w=1200&q=80",
  "https://images.unsplash.com/photo-1519741497674-611481863552?auto=format&fit=crop&w=1200&q=80",
  "https://images.unsplash.com/photo-1530103862676-de8c9debad1d?auto=format&fit=crop&w=1200&q=80",
  "https://images.unsplash.com/photo-1503676260728-1c00da094a0b?auto=format&fit=crop&w=1200&q=80",
  "https://images.unsplash.com/photo-1456735190827-d1262f71b8a3?auto=format&fit=crop&w=1200&q=80",
  "https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?auto=format&fit=crop&w=1200&q=80"
];

export const localProducts: Product[] = [
  ...buildProducts(invitationCategories, invitationVariants, 9900),
  ...buildProducts(educationCategories, educationVariants, 4900)
];

function buildProducts(
  categories: readonly (readonly [string, string, string, readonly string[]])[],
  variants: readonly string[],
  amount: number
): Product[] {
  const products: Product[] = [];
  categories.forEach(([slugBase, name, categoryId, languages]) => {
    languages.forEach((language) => {
      variants.forEach((variant) => {
        const index = products.length;
        products.push({
          id: `prod_${slugBase.replaceAll("-", "_")}_${language}_${variant}_001`,
          slug: `${language}-${slugBase}-${variant}`,
          title: { en: `${name} ${toTitleCase(variant)}` },
          description: {
            en: `Curated ${name.toLowerCase()} printable template with deterministic layout and print-ready export.`
          },
          language_codes: [language],
          category_id: categoryId,
          template_ids: [`tpl_${slugBase.replaceAll("-", "_")}_${language}_${variant}_v1`],
          preview_image: imagePool[index % imagePool.length],
          price: { currency: "INR", amount },
          rating: 4.5 + (index % 5) * 0.1,
          review_count: 10 + index,
          sales_count: 35 + index * 4,
          status: "published",
          search_keywords: [name.toLowerCase(), slugBase, categoryId, language, variant]
        });
      });
    });
  });
  return products;
}

function toTitleCase(value: string): string {
  return value.charAt(0).toUpperCase() + value.slice(1);
}


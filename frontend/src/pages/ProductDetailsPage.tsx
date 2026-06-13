import { useParams } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { useForm } from "react-hook-form";
import { z } from "zod";
import { zodResolver } from "@hookform/resolvers/zod";
import { api } from "../services/api";
import { useAppStore } from "../store/appStore";
import { t } from "../i18n";
import type React from "react";

const customizeSchema = z.object({
  name: z.string().min(1).max(80),
  eventDate: z.string().min(1).max(40),
  venue: z.string().min(1).max(160),
  email: z.string().email()
});

type CustomizeForm = z.infer<typeof customizeSchema>;

export function ProductDetailsPage() {
  const { slug = "" } = useParams();
  const locale = useAppStore((state) => state.locale);
  const { data: product } = useQuery({ queryKey: ["product", slug], queryFn: () => api.getProduct(slug), enabled: Boolean(slug) });
  const form = useForm<CustomizeForm>({
    resolver: zodResolver(customizeSchema),
    defaultValues: { name: "", eventDate: "", venue: "", email: "" }
  });

  if (!product) return <section className="container-page py-10">Loading...</section>;

  const title = product.title[locale] ?? product.title.en;

  async function onSubmit(values: CustomizeForm) {
    if (!product) return;
    const checkout = await api.createCheckout({
      email: values.email,
      product_id: product.id,
      template_id: product.template_ids[0],
      language: locale,
      custom_values: values
    });
    window.location.href = `/checkout/success?order_id=${checkout.order_id}&email=${encodeURIComponent(values.email)}`;
  }

  return (
    <section className="container-page grid gap-8 py-8 lg:grid-cols-[1fr_420px]">
      <div>
        <div className="relative overflow-hidden rounded-md border border-neutral-200 bg-white">
          <img className="aspect-[4/3] w-full object-cover" src={product.preview_image} alt={title} />
          <span className="absolute inset-x-8 top-1/2 -rotate-12 text-center text-4xl font-black text-neutral-500/40">PrintReady Preview</span>
        </div>
        <h1 className="mt-6 text-3xl font-black">{title}</h1>
        <p className="mt-3 text-lg leading-8 text-neutral-700">{product.description[locale] ?? product.description.en}</p>
        <div className="mt-6 grid gap-3 sm:grid-cols-3">
          {["PDF + PNG", "Watermarked preview", "Instant download"].map((feature) => (
            <div key={feature} className="rounded-md border border-neutral-200 bg-white p-4 font-bold">
              {feature}
            </div>
          ))}
        </div>
      </div>
      <aside className="h-fit rounded-md border border-neutral-200 bg-white p-5 shadow-sm lg:sticky lg:top-24">
        <div className="flex items-center justify-between">
          <h2 className="text-xl font-black">Customize</h2>
          <span className="text-2xl font-black">₹{Math.round(product.price.amount / 100)}</span>
        </div>
        <form className="mt-5 space-y-4" onSubmit={form.handleSubmit(onSubmit)}>
          <Field label="Name" error={form.formState.errors.name?.message}>
            <input className="h-12 w-full rounded-md border border-neutral-300 px-3 text-base" {...form.register("name")} />
          </Field>
          <Field label="Date" error={form.formState.errors.eventDate?.message}>
            <input className="h-12 w-full rounded-md border border-neutral-300 px-3 text-base" {...form.register("eventDate")} />
          </Field>
          <Field label="Venue" error={form.formState.errors.venue?.message}>
            <textarea className="min-h-24 w-full rounded-md border border-neutral-300 p-3 text-base" {...form.register("venue")} />
          </Field>
          <Field label={t(locale, "checkout.email")} error={form.formState.errors.email?.message}>
            <input className="h-12 w-full rounded-md border border-neutral-300 px-3 text-base" {...form.register("email")} />
          </Field>
          <button className="h-12 w-full rounded-md bg-leaf px-5 text-lg font-black text-white" type="submit">
            {t(locale, "checkout.pay")}
          </button>
        </form>
      </aside>
    </section>
  );
}

function Field({ label, error, children }: { label: string; error?: string; children: React.ReactNode }) {
  return (
    <label className="block">
      <span className="mb-2 block font-bold">{label}</span>
      {children}
      {error ? <span className="mt-1 block text-sm font-semibold text-rose">{error}</span> : null}
    </label>
  );
}

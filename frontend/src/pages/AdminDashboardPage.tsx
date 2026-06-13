import { Package, ReceiptIndianRupee, Users, WandSparkles } from "lucide-react";
import type React from "react";

export function AdminDashboardPage() {
  return (
    <section className="container-page py-8">
      <h1 className="text-3xl font-black">Admin Dashboard</h1>
      <div className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <Metric icon={<ReceiptIndianRupee />} label="Revenue" value="₹0" />
        <Metric icon={<Package />} label="Orders" value="0" />
        <Metric icon={<Users />} label="Customers" value="0" />
        <Metric icon={<WandSparkles />} label="Templates" value="0" />
      </div>
      <div className="mt-8 grid gap-5 lg:grid-cols-2">
        <Panel title="Products" items={["Create product", "Publish template", "Update SEO"]} />
        <Panel title="Operations" items={["Verify payments", "Support re-downloads", "Review audit logs"]} />
      </div>
    </section>
  );
}

function Metric({ icon, label, value }: { icon: React.ReactNode; label: string; value: string }) {
  return (
    <div className="rounded-md border border-neutral-200 bg-white p-5">
      <span className="text-leaf [&>svg]:h-6 [&>svg]:w-6">{icon}</span>
      <p className="mt-4 text-sm font-bold uppercase text-neutral-500">{label}</p>
      <p className="text-3xl font-black">{value}</p>
    </div>
  );
}

function Panel({ title, items }: { title: string; items: string[] }) {
  return (
    <section className="rounded-md border border-neutral-200 bg-white p-5">
      <h2 className="text-xl font-black">{title}</h2>
      <ul className="mt-4 space-y-3">
        {items.map((item) => (
          <li className="rounded-md bg-neutral-50 p-3 font-semibold" key={item}>
            {item}
          </li>
        ))}
      </ul>
    </section>
  );
}

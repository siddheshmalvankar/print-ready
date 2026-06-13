import { Link, useSearchParams } from "react-router-dom";

export function CheckoutSuccessPage() {
  const [params] = useSearchParams();
  return (
    <section className="container-page py-12">
      <div className="max-w-2xl rounded-md border border-neutral-200 bg-white p-6 shadow-sm">
        <p className="text-sm font-bold uppercase text-leaf">Payment success</p>
        <h1 className="mt-3 text-3xl font-black">Your files are being prepared</h1>
        <p className="mt-3 text-neutral-700">Order {params.get("order_id")} is ready for generation. In production this page verifies Razorpay and shows secure download links.</p>
        <Link className="mt-6 inline-flex h-12 items-center rounded-md bg-leaf px-5 font-bold text-white" to="/orders">
          View order
        </Link>
      </div>
    </section>
  );
}


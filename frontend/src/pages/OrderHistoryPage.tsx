export function OrderHistoryPage() {
  return (
    <section className="container-page py-10">
      <h1 className="text-3xl font-black">My Orders</h1>
      <form className="mt-6 grid max-w-xl gap-4 rounded-md border border-neutral-200 bg-white p-5">
        <label className="block">
          <span className="mb-2 block font-bold">Email</span>
          <input className="h-12 w-full rounded-md border border-neutral-300 px-3" type="email" />
        </label>
        <label className="block">
          <span className="mb-2 block font-bold">Order ID</span>
          <input className="h-12 w-full rounded-md border border-neutral-300 px-3" />
        </label>
        <button className="h-12 rounded-md bg-leaf px-5 font-black text-white" type="button">
          Find Downloads
        </button>
      </form>
    </section>
  );
}


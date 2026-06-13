export function StaticPage({ title }: { title: string }) {
  return (
    <section className="container-page py-10">
      <h1 className="text-3xl font-black">{title}</h1>
      <p className="mt-4 max-w-3xl text-lg leading-8 text-neutral-700">
        PrintReady India keeps customer workflows simple, secure, and transparent. This page is ready for final legal and support copy before launch.
      </p>
    </section>
  );
}


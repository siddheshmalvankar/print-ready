import { createBrowserRouter } from "react-router-dom";
import { Layout } from "../components/Layout";
import { AdminDashboardPage } from "../pages/AdminDashboardPage";
import { CheckoutSuccessPage } from "../pages/CheckoutSuccessPage";
import { HomePage } from "../pages/HomePage";
import { OrderHistoryPage } from "../pages/OrderHistoryPage";
import { ProductDetailsPage } from "../pages/ProductDetailsPage";
import { ProductListingPage } from "../pages/ProductListingPage";
import { StaticPage } from "../pages/StaticPage";

export const router = createBrowserRouter([
  {
    element: <Layout />,
    children: [
      { path: "/", element: <HomePage /> },
      { path: "/products", element: <ProductListingPage /> },
      { path: "/products/:slug", element: <ProductDetailsPage /> },
      { path: "/checkout/success", element: <CheckoutSuccessPage /> },
      { path: "/orders", element: <OrderHistoryPage /> },
      { path: "/contact", element: <StaticPage title="Contact" /> },
      { path: "/faq", element: <StaticPage title="FAQ" /> },
      { path: "/privacy-policy", element: <StaticPage title="Privacy Policy" /> },
      { path: "/terms", element: <StaticPage title="Terms" /> },
      { path: "/refund-policy", element: <StaticPage title="Refund Policy" /> },
      { path: "/admin", element: <AdminDashboardPage /> }
    ]
  }
]);


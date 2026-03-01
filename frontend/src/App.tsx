import { Routes, Route } from "react-router-dom";
import Layout from "./components/Layout";
import HomePage from "./pages/HomePage";
import TripPlannerPage from "./pages/TripPlannerPage";
import TripDetailPage from "./pages/TripDetailPage";

export default function App() {
  return (
    <Layout>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/planner" element={<TripPlannerPage />} />
        <Route path="/trips/:id" element={<TripDetailPage />} />
      </Routes>
    </Layout>
  );
}

import { Link } from "react-router-dom";
import type { ReactNode } from "react";

export default function Layout({ children }: { children: ReactNode }) {
  return (
    <div className="min-h-screen flex flex-col">
      <header className="bg-blue-600 text-white shadow-md">
        <div className="max-w-6xl mx-auto px-4 py-4 flex items-center justify-between">
          <Link to="/" className="text-xl font-bold hover:text-blue-100">
            Travel Planner
          </Link>
          <nav className="flex gap-4">
            <Link to="/" className="hover:text-blue-200">
              Home
            </Link>
            <Link to="/planner" className="hover:text-blue-200">
              Plan a Trip
            </Link>
          </nav>
        </div>
      </header>
      <main className="flex-1 max-w-6xl mx-auto px-4 py-8 w-full">{children}</main>
      <footer className="bg-gray-100 text-center text-gray-500 py-4 text-sm">
        Travel Planner &mdash; Powered by AI Agents
      </footer>
    </div>
  );
}

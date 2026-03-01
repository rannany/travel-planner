import { useState } from "react";
import { Link } from "react-router-dom";
import { createUser } from "../api/client";
import { useTrips } from "../hooks/useTrips";
import TripCard from "../components/TripCard";

export default function HomePage() {
  const [userId, setUserId] = useState<string | null>(
    localStorage.getItem("userId")
  );
  const [email, setEmail] = useState("");
  const [name, setName] = useState("");
  const [error, setError] = useState("");
  const { trips, loading, removeTrip } = useTrips(userId);

  const handleRegister = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    try {
      const user = await createUser(email, name);
      localStorage.setItem("userId", user.id);
      setUserId(user.id);
    } catch (err: any) {
      setError(err.response?.data?.detail || "Failed to create user");
    }
  };

  if (!userId) {
    return (
      <div className="max-w-md mx-auto mt-20">
        <h1 className="text-3xl font-bold text-center mb-8">
          Welcome to Travel Planner
        </h1>
        <p className="text-gray-500 text-center mb-6">
          Plan your perfect trip with AI-powered agents that find flights,
          accommodations, create itineraries, and manage your budget.
        </p>
        <form onSubmit={handleRegister} className="space-y-4 bg-white p-6 rounded-lg shadow">
          <h2 className="text-lg font-semibold">Get Started</h2>
          <input
            type="text"
            placeholder="Your name"
            value={name}
            onChange={(e) => setName(e.target.value)}
            className="w-full border rounded-lg px-4 py-2"
            required
          />
          <input
            type="email"
            placeholder="Your email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            className="w-full border rounded-lg px-4 py-2"
            required
          />
          {error && <p className="text-red-500 text-sm">{error}</p>}
          <button
            type="submit"
            className="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700"
          >
            Start Planning
          </button>
        </form>
      </div>
    );
  }

  return (
    <div>
      <div className="flex justify-between items-center mb-8">
        <h1 className="text-2xl font-bold">My Trips</h1>
        <Link
          to="/planner"
          className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700"
        >
          Plan New Trip
        </Link>
      </div>

      {loading && <p className="text-gray-400">Loading trips...</p>}

      {!loading && trips.length === 0 && (
        <div className="text-center py-20 text-gray-400">
          <p className="text-lg">No trips yet</p>
          <p className="text-sm mt-2">
            Start planning your first trip with our AI agents!
          </p>
        </div>
      )}

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {trips.map((trip) => (
          <TripCard key={trip.id} trip={trip} onDelete={removeTrip} />
        ))}
      </div>
    </div>
  );
}

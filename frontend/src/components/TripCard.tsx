import { Link } from "react-router-dom";
import type { TripSummary } from "../api/types";

interface TripCardProps {
  trip: TripSummary;
  onDelete?: (id: string) => void;
}

export default function TripCard({ trip, onDelete }: TripCardProps) {
  const statusColors: Record<string, string> = {
    draft: "bg-yellow-100 text-yellow-800",
    planned: "bg-green-100 text-green-800",
    completed: "bg-blue-100 text-blue-800",
  };

  return (
    <div className="border rounded-lg p-4 bg-white shadow-sm hover:shadow-md transition-shadow">
      <div className="flex justify-between items-start">
        <div>
          <h3 className="font-semibold text-lg">{trip.title}</h3>
          <p className="text-gray-500">{trip.destination}</p>
        </div>
        <span
          className={`text-xs px-2 py-1 rounded-full ${statusColors[trip.status] || "bg-gray-100 text-gray-800"}`}
        >
          {trip.status}
        </span>
      </div>
      {trip.start_date && trip.end_date && (
        <p className="text-sm text-gray-500 mt-2">
          {trip.start_date} to {trip.end_date}
        </p>
      )}
      {trip.estimated_cost && (
        <p className="text-sm font-medium mt-1">
          Estimated: R$ {trip.estimated_cost.toLocaleString("pt-BR")}
        </p>
      )}
      <div className="flex gap-2 mt-4">
        <Link
          to={`/trips/${trip.id}`}
          className="text-sm text-blue-600 hover:text-blue-800"
        >
          View Details
        </Link>
        {onDelete && (
          <button
            onClick={() => onDelete(trip.id)}
            className="text-sm text-red-500 hover:text-red-700"
          >
            Delete
          </button>
        )}
      </div>
    </div>
  );
}

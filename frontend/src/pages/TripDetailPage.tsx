import { useParams, Link } from "react-router-dom";
import { useTripDetail } from "../hooks/useTrips";
import ItineraryView from "../components/ItineraryView";
import BudgetBreakdown from "../components/BudgetBreakdown";

export default function TripDetailPage() {
  const { id } = useParams<{ id: string }>();
  const { trip, loading } = useTripDetail(id);

  if (loading) {
    return <p className="text-gray-400">Loading trip details...</p>;
  }

  if (!trip) {
    return (
      <div className="text-center py-20">
        <p className="text-gray-500 text-lg">Trip not found</p>
        <Link to="/" className="text-blue-600 hover:text-blue-800 mt-4 inline-block">
          Back to Home
        </Link>
      </div>
    );
  }

  return (
    <div>
      <Link to="/" className="text-blue-600 hover:text-blue-800 text-sm mb-4 inline-block">
        &larr; Back to My Trips
      </Link>

      <div className="bg-white border rounded-lg p-6 mb-6">
        <h1 className="text-2xl font-bold">{trip.title}</h1>
        <p className="text-gray-500 text-lg">{trip.destination}</p>
        <div className="flex gap-6 mt-4 text-sm text-gray-600">
          {trip.start_date && trip.end_date && (
            <span>
              {trip.start_date} to {trip.end_date}
            </span>
          )}
          <span>{trip.num_travelers} traveler(s)</span>
          <span className="capitalize">{trip.status}</span>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <ItineraryView days={trip.itinerary_days} />
        <BudgetBreakdown
          items={trip.cost_items}
          totalBudget={trip.total_budget}
          estimatedCost={trip.estimated_cost}
        />
      </div>

      {trip.raw_plan && (
        <div className="mt-6">
          <details className="bg-white border rounded-lg p-4">
            <summary className="cursor-pointer font-medium text-gray-700">
              Raw Agent Plan
            </summary>
            <pre className="mt-4 whitespace-pre-wrap text-sm text-gray-600 font-sans overflow-x-auto">
              {typeof trip.raw_plan === "string"
                ? trip.raw_plan
                : JSON.stringify(trip.raw_plan, null, 2)}
            </pre>
          </details>
        </div>
      )}
    </div>
  );
}

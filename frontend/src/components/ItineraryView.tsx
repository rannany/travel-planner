import type { ItineraryDay } from "../api/types";

interface ItineraryViewProps {
  days: ItineraryDay[];
}

export default function ItineraryView({ days }: ItineraryViewProps) {
  if (!days.length) {
    return <p className="text-gray-400">No itinerary available.</p>;
  }

  return (
    <div className="space-y-4">
      <h2 className="text-xl font-semibold">Itinerary</h2>
      {days.map((day) => (
        <div key={day.id} className="border rounded-lg p-4 bg-white">
          <div className="flex justify-between items-center mb-2">
            <h3 className="font-medium">
              Day {day.day_number}: {day.title}
            </h3>
            {day.estimated_cost && (
              <span className="text-sm text-gray-500">
                ~R$ {day.estimated_cost.toLocaleString("pt-BR")}
              </span>
            )}
          </div>
          {day.date && <p className="text-sm text-gray-400 mb-2">{day.date}</p>}
          {day.description && <p className="text-sm text-gray-600">{day.description}</p>}
          {day.activities && (
            <div className="mt-2">
              <ul className="text-sm space-y-1">
                {Array.isArray(day.activities)
                  ? day.activities.map((act: unknown, i: number) => (
                      <li key={i} className="flex items-start gap-2">
                        <span className="text-blue-500 mt-0.5">&#8226;</span>
                        <span>{typeof act === "string" ? act : JSON.stringify(act)}</span>
                      </li>
                    ))
                  : Object.entries(day.activities).map(([key, val]) => (
                      <li key={key} className="flex items-start gap-2">
                        <span className="text-blue-500 mt-0.5">&#8226;</span>
                        <span>
                          <strong>{key}:</strong> {String(val)}
                        </span>
                      </li>
                    ))}
              </ul>
            </div>
          )}
        </div>
      ))}
    </div>
  );
}

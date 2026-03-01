import type { CostItem } from "../api/types";

interface BudgetBreakdownProps {
  items: CostItem[];
  totalBudget?: number | null;
  estimatedCost?: number | null;
}

export default function BudgetBreakdown({
  items,
  totalBudget,
  estimatedCost,
}: BudgetBreakdownProps) {
  if (!items.length && !estimatedCost) {
    return <p className="text-gray-400">No budget data available.</p>;
  }

  const total = items.reduce((sum, item) => sum + item.amount, 0);
  const overBudget = totalBudget && total > totalBudget;

  const categoryColors: Record<string, string> = {
    flights: "bg-blue-500",
    accommodation: "bg-green-500",
    daily_expenses: "bg-yellow-500",
    extra_costs: "bg-purple-500",
    contingency_10_percent: "bg-gray-400",
  };

  return (
    <div className="space-y-4">
      <h2 className="text-xl font-semibold">Budget Breakdown</h2>

      {totalBudget && (
        <div className="flex justify-between items-center p-3 bg-white border rounded-lg">
          <span className="text-gray-600">Total Budget</span>
          <span className="font-semibold">R$ {totalBudget.toLocaleString("pt-BR")}</span>
        </div>
      )}

      {estimatedCost && (
        <div
          className={`flex justify-between items-center p-3 border rounded-lg ${
            overBudget ? "bg-red-50 border-red-200" : "bg-green-50 border-green-200"
          }`}
        >
          <span className="text-gray-600">Estimated Cost</span>
          <span className={`font-semibold ${overBudget ? "text-red-600" : "text-green-600"}`}>
            R$ {estimatedCost.toLocaleString("pt-BR")}
          </span>
        </div>
      )}

      <div className="space-y-2">
        {items.map((item) => (
          <div key={item.id} className="flex items-center gap-3 p-3 bg-white border rounded-lg">
            <div
              className={`w-3 h-3 rounded-full ${categoryColors[item.category] || "bg-gray-300"}`}
            />
            <div className="flex-1">
              <p className="text-sm font-medium">{item.description}</p>
              <p className="text-xs text-gray-400">
                {item.category} {item.is_estimated && "(estimated)"}
              </p>
            </div>
            <span className="font-medium">
              {item.currency} {item.amount.toLocaleString("pt-BR")}
            </span>
          </div>
        ))}
      </div>

      {items.length > 0 && (
        <div className="flex justify-between items-center p-3 bg-gray-50 border rounded-lg font-semibold">
          <span>Total</span>
          <span>R$ {total.toLocaleString("pt-BR")}</span>
        </div>
      )}
    </div>
  );
}

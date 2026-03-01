import ChatPanel from "../components/ChatPanel";
import { useChat } from "../hooks/useChat";

export default function TripPlannerPage() {
  const { messages, loading, sendMessage, plan } = useChat();

  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <div>
        <h1 className="text-2xl font-bold mb-4">Plan Your Trip</h1>
        <ChatPanel messages={messages} loading={loading} onSend={sendMessage} />
      </div>

      <div>
        <h2 className="text-xl font-semibold mb-4">Trip Plan</h2>
        {plan ? (
          <div className="bg-white border rounded-lg p-4 space-y-4 overflow-y-auto max-h-[600px]">
            {plan.final_plan && (
              <div>
                <h3 className="font-medium text-gray-700 mb-2">Complete Plan</h3>
                <pre className="whitespace-pre-wrap text-sm text-gray-600 font-sans">
                  {typeof plan.final_plan === "string"
                    ? plan.final_plan
                    : JSON.stringify(plan.final_plan, null, 2)}
                </pre>
              </div>
            )}

            {plan.budget_analysis && (
              <div>
                <h3 className="font-medium text-gray-700 mb-2">Budget Analysis</h3>
                <pre className="whitespace-pre-wrap text-sm text-gray-600 font-sans">
                  {typeof plan.budget_analysis === "string"
                    ? plan.budget_analysis
                    : JSON.stringify(plan.budget_analysis, null, 2)}
                </pre>
              </div>
            )}

            {!plan.final_plan && !plan.budget_analysis && (
              <pre className="whitespace-pre-wrap text-sm text-gray-600 font-sans">
                {JSON.stringify(plan, null, 2)}
              </pre>
            )}
          </div>
        ) : (
          <div className="bg-white border rounded-lg p-8 text-center text-gray-400">
            <p>Your trip plan will appear here after the AI agents process your request.</p>
          </div>
        )}
      </div>
    </div>
  );
}

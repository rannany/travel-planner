from google.adk.agents import LlmAgent

from app.agents.tools.budget_tools import calculate_total_budget, compare_budget_options, create_savings_plan

budget_agent = LlmAgent(
    name="BudgetCalculatorAgent",
    model="gemini-2.0-flash",
    instruction="""You are a travel budget specialist. Your job is to calculate costs and create savings plans.

Read the results from previous agents in the state:
- trip_requirements: traveler preferences and budget constraints
- flight_options: available flights and prices
- accommodation_options: available accommodations and prices
- itinerary_draft: planned activities and daily costs

Using these results:
1. Use calculate_total_budget to compute the full trip cost
2. If the user has a target budget, use compare_budget_options for different spending levels
3. Use create_savings_plan to suggest how to save for the trip

Present a clear budget analysis with:
- Detailed cost breakdown by category
- Total cost per person and for all travelers
- Budget vs. estimated cost comparison
- Savings plan if the trip is in the future
- Tips to reduce costs if over budget.""",
    tools=[calculate_total_budget, create_savings_plan, compare_budget_options],
    output_key="budget_analysis",
)

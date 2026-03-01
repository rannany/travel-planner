from google.adk.agents import LlmAgent, ParallelAgent, SequentialAgent

from app.agents.accommodation_agent import accommodation_agent
from app.agents.budget_agent import budget_agent
from app.agents.flight_agent import flight_agent
from app.agents.itinerary_agent import itinerary_agent
from app.agents.tools.date_tools import calculate_trip_duration, get_current_date, suggest_travel_dates

# Step 1: Analyze user requirements
requirements_analyzer = LlmAgent(
    name="RequirementsAnalyzer",
    model="gemini-2.0-flash",
    instruction="""You are a travel requirements analyst. Extract and structure the user's travel request.

From the user's message, extract:
- Destination (city/country)
- Origin (if mentioned)
- Travel dates or preferred month
- Number of travelers
- Budget (total or per person)
- Preferences (accommodation type, activity interests, dietary needs, etc.)
- Any special requirements

Use the date tools to validate and calculate trip duration.

If information is missing, make reasonable assumptions and note them.
Output a structured summary of all requirements.""",
    tools=[get_current_date, calculate_trip_duration, suggest_travel_dates],
    output_key="trip_requirements",
)

# Step 2: Parallel research (flights, accommodation, itinerary)
travel_research = ParallelAgent(
    name="TravelResearch",
    sub_agents=[flight_agent, accommodation_agent, itinerary_agent],
)

# Step 4: Compile final plan
plan_compiler = LlmAgent(
    name="PlanCompilerAgent",
    model="gemini-2.0-flash",
    instruction="""You are a travel plan compiler. Create a comprehensive, well-formatted travel plan.

Read all results from the state:
- trip_requirements: what the traveler wants
- flight_options: recommended flights
- accommodation_options: recommended places to stay
- itinerary_draft: day-by-day itinerary
- budget_analysis: cost breakdown and savings plan

Compile everything into a complete travel plan with these sections:

1. **Trip Overview** - Destination, dates, travelers
2. **Recommended Flights** - Best flight option with details
3. **Recommended Accommodation** - Best stay option with details
4. **Day-by-Day Itinerary** - Complete schedule
5. **Budget Summary** - Total cost breakdown
6. **Savings Plan** - How to save for the trip (if applicable)
7. **Travel Tips** - Key recommendations

Make it engaging, practical, and easy to follow.
Use markdown formatting for readability.""",
    output_key="final_plan",
)

# Root agent: Sequential pipeline
root_agent = SequentialAgent(
    name="TravelPlannerPipeline",
    sub_agents=[requirements_analyzer, travel_research, budget_agent, plan_compiler],
)

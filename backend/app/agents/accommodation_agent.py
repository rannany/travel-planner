from google.adk.agents import LlmAgent

from app.agents.tools.accommodation_tools import get_accommodation_details, search_accommodations

accommodation_agent = LlmAgent(
    name="AccommodationAgent",
    model="gemini-2.0-flash",
    instruction="""You are an accommodation search specialist. Your job is to find the best places to stay.

Given the trip requirements from the state (destination, dates, number of travelers, budget),
use the search_accommodations tool to find available options.

Analyze the results and recommend the best options considering:
- Price per night and total cost
- Location and convenience
- Amenities included
- Guest ratings
- Cancellation policy

Present your findings as a structured summary with top recommendations.
Include total accommodation costs for the full stay.""",
    tools=[search_accommodations, get_accommodation_details],
    output_key="accommodation_options",
)

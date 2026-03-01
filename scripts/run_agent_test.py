"""Test script to verify the agent pipeline works end-to-end."""

import asyncio
import sys
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent.parent / "backend"))

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

from app.agents.coordinator import root_agent


async def main():
    session_service = InMemorySessionService()
    runner = Runner(agent=root_agent, app_name="travel_planner_test", session_service=session_service)

    session = await session_service.create_session(
        app_name="travel_planner_test", user_id="test_user"
    )

    test_message = (
        "Quero planejar uma viagem para Florianópolis em julho, "
        "saindo de São Paulo. Somos 2 pessoas e temos um orçamento "
        "de R$ 5.000 no total. Gostamos de praia e gastronomia."
    )

    print(f"User: {test_message}\n")
    print("=" * 60)
    print("Processing through agent pipeline...")
    print("=" * 60)

    from google.genai.types import Content, Part

    user_content = Content(role="user", parts=[Part(text=test_message)])

    final_response = ""
    async for event in runner.run_async(
        user_id=session.user_id,
        session_id=session.id,
        new_message=user_content,
    ):
        if event.is_final_response() and event.content and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    final_response += part.text

    print(f"\nAgent Response:\n{final_response}")

    # Check state
    updated_session = await session_service.get_session(
        app_name="travel_planner_test",
        user_id=session.user_id,
        session_id=session.id,
    )
    if updated_session:
        state = updated_session.state
        print("\n" + "=" * 60)
        print("State keys:", list(state.keys()))
        for key in ["trip_requirements", "flight_options", "accommodation_options", "itinerary_draft", "budget_analysis", "final_plan"]:
            if key in state:
                value = str(state[key])
                print(f"\n{key}: {value[:200]}...")


if __name__ == "__main__":
    asyncio.run(main())

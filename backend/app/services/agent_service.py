"""Agent service wrapping ADK Runner in library mode."""

import uuid

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part

from loguru import logger

from app.agents.coordinator import root_agent

APP_NAME = "travel_planner"

session_service = InMemorySessionService()
runner = Runner(agent=root_agent, app_name=APP_NAME, session_service=session_service)


async def create_session(user_id: str | None = None) -> dict:
    """Create a new agent chat session."""
    uid = user_id or str(uuid.uuid4())
    session = await session_service.create_session(app_name=APP_NAME, user_id=uid)
    logger.info("Chat session created: session_id={} user_id={}", session.id, uid)
    return {"session_id": session.id, "user_id": uid}


async def send_message(session_id: str, message: str, user_id: str | None = None) -> dict:
    """Send a message to the agent pipeline and get a response."""
    uid = user_id or "anonymous"
    user_content = Content(role="user", parts=[Part(text=message)])

    logger.info("Agent request: session_id={} message_length={}", session_id, len(message))

    final_response = ""
    try:
        async for event in runner.run_async(
            user_id=uid,
            session_id=session_id,
            new_message=user_content,
        ):
            if event.is_final_response() and event.content and event.content.parts:
                for part in event.content.parts:
                    if part.text:
                        final_response += part.text
    except Exception:
        logger.exception("Agent pipeline failed: session_id={}", session_id)
        raise

    logger.info("Agent response: session_id={} response_length={}", session_id, len(final_response))

    # Try to get plan from session state
    plan = None
    session = await session_service.get_session(
        app_name=APP_NAME, user_id=uid, session_id=session_id
    )
    if session and session.state:
        plan = {}
        for key in ["trip_requirements", "flight_options", "accommodation_options",
                     "itinerary_draft", "budget_analysis", "final_plan"]:
            if key in session.state:
                plan[key] = session.state[key]

    return {
        "session_id": session_id,
        "response": final_response,
        "plan": plan if plan else None,
    }

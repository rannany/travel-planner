"""Trip persistence service - bridges agent output with database."""

import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from loguru import logger

from app.db import crud
from app.db.schemas import CostItemCreate, ItineraryDayCreate, TripCreate


async def save_plan_as_trip(
    session: AsyncSession,
    user_id: uuid.UUID,
    plan: dict,
    agent_session_id: str | None = None,
) -> dict:
    """Save an agent-generated plan as a Trip with itinerary and costs."""
    requirements = plan.get("trip_requirements", {})
    budget = plan.get("budget_analysis", {})

    destination = ""
    if isinstance(requirements, str):
        destination = "Destination from plan"
    elif isinstance(requirements, dict):
        destination = requirements.get("destination", "Unknown")

    breakdown = {}
    if isinstance(budget, dict):
        breakdown = budget.get("breakdown", {})

    cost_items = []
    for category, amount in breakdown.items():
        if isinstance(amount, (int, float)) and amount > 0:
            cost_items.append(CostItemCreate(
                category=category,
                description=category.replace("_", " ").title(),
                amount=float(amount),
            ))

    total_cost = None
    if isinstance(budget, dict):
        total_cost = budget.get("total_with_contingency")

    trip_data = TripCreate(
        user_id=user_id,
        title=f"Trip to {destination}",
        destination=destination,
        status="planned",
        agent_session_id=agent_session_id,
        raw_plan=plan,
        estimated_cost=total_cost,
        cost_items=cost_items,
    )

    trip = await crud.create_trip(session, trip_data)
    logger.info("Trip saved: trip_id={} destination={} user_id={}", trip.id, destination, user_id)
    return {"trip_id": str(trip.id), "status": "saved"}

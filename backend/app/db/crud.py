from __future__ import annotations

import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.db.models import CostItem, ItineraryDay, Trip, User
from app.db.schemas import CostItemCreate, ItineraryDayCreate, TripCreate, TripUpdate, UserCreate


# --- User ---
async def create_user(session: AsyncSession, data: UserCreate) -> User:
    user = User(email=data.email, name=data.name)
    session.add(user)
    await session.commit()
    await session.refresh(user)
    return user


async def get_user(session: AsyncSession, user_id: uuid.UUID) -> User | None:
    return await session.get(User, user_id)


async def get_user_by_email(session: AsyncSession, email: str) -> User | None:
    result = await session.execute(select(User).where(User.email == email))
    return result.scalar_one_or_none()


# --- Trip ---
async def create_trip(session: AsyncSession, data: TripCreate) -> Trip:
    trip = Trip(
        user_id=data.user_id,
        title=data.title,
        destination=data.destination,
        start_date=data.start_date,
        end_date=data.end_date,
        num_travelers=data.num_travelers,
        total_budget=data.total_budget,
        estimated_cost=data.estimated_cost,
        status=data.status,
        agent_session_id=data.agent_session_id,
        raw_plan=data.raw_plan,
    )
    for day_data in data.itinerary_days:
        trip.itinerary_days.append(ItineraryDay(**day_data.model_dump()))
    for cost_data in data.cost_items:
        trip.cost_items.append(CostItem(**cost_data.model_dump()))

    session.add(trip)
    await session.commit()
    await session.refresh(trip, ["itinerary_days", "cost_items"])
    return trip


async def get_trip(session: AsyncSession, trip_id: uuid.UUID) -> Trip | None:
    result = await session.execute(
        select(Trip)
        .options(selectinload(Trip.itinerary_days), selectinload(Trip.cost_items))
        .where(Trip.id == trip_id)
    )
    return result.scalar_one_or_none()


async def list_trips(session: AsyncSession, user_id: uuid.UUID) -> list[Trip]:
    result = await session.execute(
        select(Trip).where(Trip.user_id == user_id).order_by(Trip.created_at.desc())
    )
    return list(result.scalars().all())


async def update_trip(session: AsyncSession, trip_id: uuid.UUID, data: TripUpdate) -> Trip | None:
    trip = await get_trip(session, trip_id)
    if not trip:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(trip, field, value)
    await session.commit()
    await session.refresh(trip, ["itinerary_days", "cost_items"])
    return trip


async def delete_trip(session: AsyncSession, trip_id: uuid.UUID) -> bool:
    trip = await session.get(Trip, trip_id)
    if not trip:
        return False
    await session.delete(trip)
    await session.commit()
    return True

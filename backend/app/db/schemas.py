import uuid
from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel


# --- User ---
class UserCreate(BaseModel):
    email: str
    name: str


class UserRead(BaseModel):
    id: uuid.UUID
    email: str
    name: str
    created_at: datetime

    model_config = {"from_attributes": True}


# --- CostItem ---
class CostItemCreate(BaseModel):
    category: str
    description: str
    amount: float
    currency: str = "BRL"
    is_estimated: bool = True


class CostItemRead(BaseModel):
    id: uuid.UUID
    category: str
    description: str
    amount: float
    currency: str
    is_estimated: bool

    model_config = {"from_attributes": True}


# --- ItineraryDay ---
class ItineraryDayCreate(BaseModel):
    day_number: int
    date: Optional[date] = None
    title: str
    description: Optional[str] = None
    activities: Optional[dict] = None
    estimated_cost: Optional[float] = None


class ItineraryDayRead(BaseModel):
    id: uuid.UUID
    day_number: int
    date: Optional[date]
    title: str
    description: Optional[str]
    activities: Optional[dict]
    estimated_cost: Optional[float]

    model_config = {"from_attributes": True}


# --- Trip ---
class TripCreate(BaseModel):
    user_id: uuid.UUID
    title: str
    destination: str
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    num_travelers: int = 1
    total_budget: Optional[float] = None
    estimated_cost: Optional[float] = None
    status: str = "draft"
    agent_session_id: Optional[str] = None
    raw_plan: Optional[dict] = None
    itinerary_days: list[ItineraryDayCreate] = []
    cost_items: list[CostItemCreate] = []


class TripUpdate(BaseModel):
    title: Optional[str] = None
    destination: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    num_travelers: Optional[int] = None
    total_budget: Optional[float] = None
    estimated_cost: Optional[float] = None
    status: Optional[str] = None
    raw_plan: Optional[dict] = None


class TripRead(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    title: str
    destination: str
    start_date: Optional[date]
    end_date: Optional[date]
    num_travelers: int
    total_budget: Optional[float]
    estimated_cost: Optional[float]
    status: str
    agent_session_id: Optional[str]
    raw_plan: Optional[dict]
    created_at: datetime
    updated_at: datetime
    itinerary_days: list[ItineraryDayRead] = []
    cost_items: list[CostItemRead] = []

    model_config = {"from_attributes": True}


class TripSummary(BaseModel):
    id: uuid.UUID
    title: str
    destination: str
    start_date: Optional[date]
    end_date: Optional[date]
    status: str
    estimated_cost: Optional[float]
    created_at: datetime

    model_config = {"from_attributes": True}


# --- Chat ---
class ChatSessionCreate(BaseModel):
    user_id: Optional[uuid.UUID] = None


class ChatSessionResponse(BaseModel):
    session_id: str
    user_id: str


class ChatMessage(BaseModel):
    session_id: str
    message: str
    user_id: Optional[str] = None


class ChatResponse(BaseModel):
    session_id: str
    response: str
    plan: Optional[dict] = None

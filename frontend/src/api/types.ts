export interface User {
  id: string;
  email: string;
  name: string;
  created_at: string;
}

export interface CostItem {
  id: string;
  category: string;
  description: string;
  amount: number;
  currency: string;
  is_estimated: boolean;
}

export interface ItineraryDay {
  id: string;
  day_number: number;
  date: string | null;
  title: string;
  description: string | null;
  activities: Record<string, unknown> | null;
  estimated_cost: number | null;
}

export interface Trip {
  id: string;
  user_id: string;
  title: string;
  destination: string;
  start_date: string | null;
  end_date: string | null;
  num_travelers: number;
  total_budget: number | null;
  estimated_cost: number | null;
  status: string;
  agent_session_id: string | null;
  raw_plan: Record<string, unknown> | null;
  created_at: string;
  updated_at: string;
  itinerary_days: ItineraryDay[];
  cost_items: CostItem[];
}

export interface TripSummary {
  id: string;
  title: string;
  destination: string;
  start_date: string | null;
  end_date: string | null;
  status: string;
  estimated_cost: number | null;
  created_at: string;
}

export interface ChatSession {
  session_id: string;
  user_id: string;
}

export interface ChatResponse {
  session_id: string;
  response: string;
  plan: Record<string, unknown> | null;
}

export interface ChatMessageItem {
  role: "user" | "assistant";
  content: string;
  plan?: Record<string, unknown> | null;
}

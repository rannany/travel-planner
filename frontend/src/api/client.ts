import axios from "axios";
import type { ChatResponse, ChatSession, Trip, TripSummary, User } from "./types";

const api = axios.create({
  baseURL: "",
});

// Users
export async function createUser(email: string, name: string): Promise<User> {
  const { data } = await api.post("/api/users", { email, name });
  return data;
}

export async function getUser(id: string): Promise<User> {
  const { data } = await api.get(`/api/users/${id}`);
  return data;
}

// Chat
export async function createChatSession(userId?: string): Promise<ChatSession> {
  const { data } = await api.post("/api/chat/sessions", {
    user_id: userId || null,
  });
  return data;
}

export async function sendChatMessage(
  sessionId: string,
  message: string,
  userId?: string
): Promise<ChatResponse> {
  const { data } = await api.post("/api/chat", {
    session_id: sessionId,
    message,
    user_id: userId || null,
  });
  return data;
}

// Trips
export async function createTrip(tripData: Record<string, unknown>): Promise<Trip> {
  const { data } = await api.post("/api/trips", tripData);
  return data;
}

export async function listTrips(userId: string): Promise<TripSummary[]> {
  const { data } = await api.get("/api/trips", { params: { user_id: userId } });
  return data;
}

export async function getTrip(id: string): Promise<Trip> {
  const { data } = await api.get(`/api/trips/${id}`);
  return data;
}

export async function deleteTrip(id: string): Promise<void> {
  await api.delete(`/api/trips/${id}`);
}

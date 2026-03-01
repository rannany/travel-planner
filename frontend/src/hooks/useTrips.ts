import { useCallback, useEffect, useState } from "react";
import { deleteTrip, getTrip, listTrips } from "../api/client";
import type { Trip, TripSummary } from "../api/types";

export function useTrips(userId: string | null) {
  const [trips, setTrips] = useState<TripSummary[]>([]);
  const [loading, setLoading] = useState(false);

  const fetchTrips = useCallback(async () => {
    if (!userId) return;
    setLoading(true);
    try {
      const data = await listTrips(userId);
      setTrips(data);
    } catch {
      setTrips([]);
    } finally {
      setLoading(false);
    }
  }, [userId]);

  useEffect(() => {
    fetchTrips();
  }, [fetchTrips]);

  const removeTrip = useCallback(
    async (id: string) => {
      await deleteTrip(id);
      await fetchTrips();
    },
    [fetchTrips]
  );

  return { trips, loading, fetchTrips, removeTrip };
}

export function useTripDetail(tripId: string | undefined) {
  const [trip, setTrip] = useState<Trip | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!tripId) return;
    setLoading(true);
    getTrip(tripId)
      .then(setTrip)
      .catch(() => setTrip(null))
      .finally(() => setLoading(false));
  }, [tripId]);

  return { trip, loading };
}

"""Mock flight search tools. Same signature as future real API integration."""

import random


def search_flights(origin: str, destination: str, departure_date: str, return_date: str, num_passengers: int = 1) -> dict:
    """Search for available flights between two cities.

    Args:
        origin: Departure city or airport code.
        destination: Arrival city or airport code.
        departure_date: Departure date in YYYY-MM-DD format.
        return_date: Return date in YYYY-MM-DD format.
        num_passengers: Number of passengers.

    Returns:
        Dictionary with flight options including prices and schedules.
    """
    airlines = ["LATAM", "Gol", "Azul", "Avianca", "TAP", "Air France", "Emirates"]
    options = []
    for i in range(3):
        airline = random.choice(airlines)
        base_price = random.randint(800, 4500)
        options.append({
            "id": f"FL-{random.randint(1000, 9999)}",
            "airline": airline,
            "origin": origin,
            "destination": destination,
            "departure_date": departure_date,
            "return_date": return_date,
            "departure_time": f"{random.randint(6, 22):02d}:{random.choice(['00', '30'])}",
            "arrival_time": f"{random.randint(6, 22):02d}:{random.choice(['00', '30'])}",
            "stops": random.randint(0, 2),
            "duration_hours": round(random.uniform(2, 14), 1),
            "price_per_person": base_price,
            "total_price": base_price * num_passengers,
            "currency": "BRL",
            "cabin_class": "economy",
        })
    options.sort(key=lambda x: x["total_price"])
    return {
        "origin": origin,
        "destination": destination,
        "options": options,
        "search_date": departure_date,
    }


def get_flight_details(flight_id: str) -> dict:
    """Get detailed information about a specific flight.

    Args:
        flight_id: The flight identifier.

    Returns:
        Dictionary with detailed flight information.
    """
    return {
        "id": flight_id,
        "baggage_included": "1 checked bag (23kg) + 1 carry-on (10kg)",
        "meal_included": True,
        "refundable": False,
        "change_fee": 250.00,
        "currency": "BRL",
    }

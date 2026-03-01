"""Mock itinerary/attractions tools. Same signature as future real API integration."""

import random


def search_attractions(destination: str, categories: list[str] | None = None) -> dict:
    """Search for tourist attractions and activities in a destination.

    Args:
        destination: The city or area to search in.
        categories: Optional filter by categories (e.g., ['museum', 'beach', 'restaurant']).

    Returns:
        Dictionary with attraction options.
    """
    all_attractions = [
        {"name": f"Museu de {destination}", "category": "museum", "duration_hours": 2, "price": 30, "rating": 4.5},
        {"name": f"Praia de {destination}", "category": "beach", "duration_hours": 4, "price": 0, "rating": 4.8},
        {"name": f"Centro Histórico de {destination}", "category": "landmark", "duration_hours": 3, "price": 0, "rating": 4.6},
        {"name": f"Restaurante Típico de {destination}", "category": "restaurant", "duration_hours": 1.5, "price": 80, "rating": 4.7},
        {"name": f"Tour de Barco em {destination}", "category": "tour", "duration_hours": 3, "price": 150, "rating": 4.4},
        {"name": f"Parque Natural de {destination}", "category": "nature", "duration_hours": 4, "price": 20, "rating": 4.9},
        {"name": f"Feira de Artesanato de {destination}", "category": "shopping", "duration_hours": 2, "price": 0, "rating": 4.3},
        {"name": f"Mirante de {destination}", "category": "landmark", "duration_hours": 1, "price": 15, "rating": 4.7},
    ]

    if categories:
        filtered = [a for a in all_attractions if a["category"] in categories]
    else:
        filtered = all_attractions

    for i, attr in enumerate(filtered):
        attr["id"] = f"ATR-{1000 + i}"
        attr["currency"] = "BRL"

    return {
        "destination": destination,
        "attractions": filtered,
    }


def get_local_tips(destination: str) -> dict:
    """Get local travel tips for a destination.

    Args:
        destination: The destination city.

    Returns:
        Dictionary with local tips and recommendations.
    """
    return {
        "destination": destination,
        "tips": [
            f"The best time to visit {destination} is during the dry season.",
            "Always carry sunscreen and water when exploring outdoors.",
            "Local transportation apps are often cheaper than taxis.",
            "Try the local street food for an authentic experience.",
            "Book popular attractions in advance to avoid long queues.",
        ],
        "local_transport": {
            "options": ["Bus", "Uber/99", "Taxi", "Bike rental"],
            "average_cost_per_day": random.randint(20, 80),
            "currency": "BRL",
        },
        "average_meal_cost": {
            "budget": random.randint(20, 40),
            "mid_range": random.randint(50, 100),
            "fine_dining": random.randint(120, 300),
            "currency": "BRL",
        },
    }

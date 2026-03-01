"""Mock accommodation search tools. Same signature as future real API integration."""

import random


def search_accommodations(destination: str, check_in: str, check_out: str, guests: int = 1, max_price_per_night: float | None = None) -> dict:
    """Search for available accommodations in a destination.

    Args:
        destination: The city or area to search in.
        check_in: Check-in date in YYYY-MM-DD format.
        check_out: Check-out date in YYYY-MM-DD format.
        guests: Number of guests.
        max_price_per_night: Maximum price per night filter.

    Returns:
        Dictionary with accommodation options.
    """
    types = ["Hotel", "Hostel", "Airbnb", "Pousada", "Resort"]
    names = [
        f"{destination} Grand Hotel", f"Pousada Sol de {destination}",
        f"Hostel Backpackers {destination}", f"Airbnb Centro {destination}",
        f"{destination} Beach Resort",
    ]
    options = []
    for i in range(4):
        price = random.randint(80, 800)
        if max_price_per_night and price > max_price_per_night:
            price = int(max_price_per_night * random.uniform(0.5, 0.95))
        rating = round(random.uniform(7.0, 9.8), 1)
        options.append({
            "id": f"ACC-{random.randint(1000, 9999)}",
            "name": names[i % len(names)],
            "type": types[i % len(types)],
            "destination": destination,
            "check_in": check_in,
            "check_out": check_out,
            "price_per_night": price,
            "currency": "BRL",
            "rating": rating,
            "amenities": random.sample(
                ["Wi-Fi", "Pool", "Breakfast", "AC", "Parking", "Gym", "Kitchen", "Laundry"],
                k=random.randint(3, 6),
            ),
            "location": random.choice(["Centro", "Praia", "Bairro histórico", "Zona Sul"]),
            "cancellation": random.choice(["Free cancellation", "Non-refundable", "48h policy"]),
        })
    options.sort(key=lambda x: x["price_per_night"])
    return {
        "destination": destination,
        "options": options,
    }


def get_accommodation_details(accommodation_id: str) -> dict:
    """Get detailed information about a specific accommodation.

    Args:
        accommodation_id: The accommodation identifier.

    Returns:
        Dictionary with detailed accommodation information.
    """
    return {
        "id": accommodation_id,
        "description": "Comfortable accommodation with great location and amenities.",
        "check_in_time": "14:00",
        "check_out_time": "11:00",
        "rules": ["No smoking", "No pets", "Quiet hours 22:00-08:00"],
    }

"""Mock budget calculation tools."""


def calculate_total_budget(
    flight_cost: float,
    accommodation_cost: float,
    daily_expenses: float,
    num_days: int,
    num_travelers: int = 1,
    extra_costs: float = 0,
) -> dict:
    """Calculate the total trip budget with breakdown.

    Args:
        flight_cost: Total flight cost for all travelers.
        accommodation_cost: Total accommodation cost.
        daily_expenses: Estimated daily expenses per person (food, transport, activities).
        num_days: Number of days.
        num_travelers: Number of travelers.
        extra_costs: Any additional costs (insurance, visa, etc.).

    Returns:
        Dictionary with detailed budget breakdown.
    """
    total_daily = daily_expenses * num_days * num_travelers
    subtotal = flight_cost + accommodation_cost + total_daily + extra_costs
    contingency = subtotal * 0.10

    return {
        "breakdown": {
            "flights": flight_cost,
            "accommodation": accommodation_cost,
            "daily_expenses": total_daily,
            "extra_costs": extra_costs,
            "contingency_10_percent": round(contingency, 2),
        },
        "subtotal": round(subtotal, 2),
        "total_with_contingency": round(subtotal + contingency, 2),
        "per_person": round((subtotal + contingency) / num_travelers, 2),
        "currency": "BRL",
        "num_travelers": num_travelers,
        "num_days": num_days,
    }


def create_savings_plan(
    total_needed: float,
    months_until_trip: int,
    current_savings: float = 0,
) -> dict:
    """Create a savings plan to reach the trip budget.

    Args:
        total_needed: Total amount needed for the trip.
        months_until_trip: Number of months until the trip.
        current_savings: Amount already saved.

    Returns:
        Dictionary with monthly savings plan.
    """
    remaining = total_needed - current_savings
    if months_until_trip <= 0:
        months_until_trip = 1
    monthly_amount = remaining / months_until_trip

    plan = []
    accumulated = current_savings
    for month in range(1, months_until_trip + 1):
        accumulated += monthly_amount
        plan.append({
            "month": month,
            "save_amount": round(monthly_amount, 2),
            "accumulated": round(accumulated, 2),
            "progress_percent": round((accumulated / total_needed) * 100, 1),
        })

    return {
        "total_needed": total_needed,
        "current_savings": current_savings,
        "remaining": round(remaining, 2),
        "monthly_savings": round(monthly_amount, 2),
        "months": months_until_trip,
        "plan": plan,
        "currency": "BRL",
    }


def compare_budget_options(options: list[dict]) -> dict:
    """Compare different budget options for a trip.

    Args:
        options: List of budget option dicts, each with 'label' and 'total' keys.

    Returns:
        Dictionary with comparison analysis.
    """
    if not options:
        return {"error": "No options provided"}

    sorted_opts = sorted(options, key=lambda x: x.get("total", 0))
    cheapest = sorted_opts[0]
    most_expensive = sorted_opts[-1]

    return {
        "cheapest": cheapest,
        "most_expensive": most_expensive,
        "savings_potential": round(most_expensive.get("total", 0) - cheapest.get("total", 0), 2),
        "options_ranked": sorted_opts,
        "currency": "BRL",
    }

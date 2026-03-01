"""Date utility tools for agents."""

from datetime import datetime, timedelta


def get_current_date() -> str:
    """Returns the current date in YYYY-MM-DD format."""
    return datetime.now().strftime("%Y-%m-%d")


def calculate_trip_duration(start_date: str, end_date: str) -> dict:
    """Calculate the number of days between two dates.

    Args:
        start_date: Start date in YYYY-MM-DD format.
        end_date: End date in YYYY-MM-DD format.

    Returns:
        Dictionary with total_days and total_nights.
    """
    start = datetime.strptime(start_date, "%Y-%m-%d")
    end = datetime.strptime(end_date, "%Y-%m-%d")
    delta = end - start
    return {
        "total_days": delta.days + 1,
        "total_nights": delta.days,
        "start_date": start_date,
        "end_date": end_date,
    }


def suggest_travel_dates(destination: str, month: str) -> dict:
    """Suggest optimal travel dates based on destination and preferred month.

    Args:
        destination: The travel destination.
        month: Preferred month (e.g., 'March', 'July').

    Returns:
        Dictionary with suggested date ranges and reasoning.
    """
    month_map = {
        "january": 1, "february": 2, "march": 3, "april": 4,
        "may": 5, "june": 6, "july": 7, "august": 8,
        "september": 9, "october": 10, "november": 11, "december": 12,
    }
    month_num = month_map.get(month.lower(), 6)
    year = datetime.now().year
    if month_num <= datetime.now().month:
        year += 1

    start = datetime(year, month_num, 10)
    end = start + timedelta(days=7)

    return {
        "destination": destination,
        "suggested_start": start.strftime("%Y-%m-%d"),
        "suggested_end": end.strftime("%Y-%m-%d"),
        "reasoning": f"Mid-{month} is typically a good time to visit {destination} with moderate prices and good weather.",
    }

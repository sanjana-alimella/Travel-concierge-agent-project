import re
from datetime import datetime

USD_TO_INR = 83.0


def validate_input(value):
    """Validate that input is not empty"""
    if not value or value.strip() == "":
        return False
    return True


def validate_destination(destination):
    """Validate destination input"""
    if not destination or not destination.strip():
        return False
    if len(destination.strip()) < 2:
        return False
    # Check for valid characters (letters, numbers, spaces, hyphens)
    if not re.match(r"^[a-zA-Z0-9\s\-,\.]+$", destination):
        return False
    return True


def validate_date(date_str):
    """Validate date string"""
    try:
        date = datetime.strptime(date_str, "%Y-%m-%d")
        if date < datetime.now():
            return False
        return True
    except:
        return False


def format_currency(amount):
    """Format amount as currency"""
    return f"INR {amount:,.2f}"


def calculate_total_cost(hotels, activities, days, include_flights=True):
    """Calculate total estimated trip cost"""
    hotel_avg = sum(h['price_per_night'] for h in hotels) / len(hotels) if hotels else 0
    hotel_total = hotel_avg * days
    
    activity_total = sum(a['price'] for a in activities) if activities else 0
    flight_estimate = 500 if include_flights else 0
    food_transport = 50 * days
    
    return hotel_total + activity_total + flight_estimate + food_transport


def generate_booking_summary(plan):
    """Generate a booking summary for download"""
    summary = f"""
{'='*60}
TRAVEL BOOKING SUMMARY
{'='*60}

DESTINATION: {plan['destination']}
DURATION: {plan['days']} days
CHECK-IN DATE: {plan['check_in_date']}
BUDGET LEVEL: {plan['budget']}
INTERESTS: {plan['interests']}

{'='*60}
ESTIMATED COSTS
{'='*60}
Total Estimated Cost: INR {plan['estimated_total'] * USD_TO_INR:,.2f}

HOTELS:
"""
    
    for idx, hotel in enumerate(plan['hotels'], 1):
        total_hotel = hotel['price_per_night'] * plan['days']
        summary += f"\n{idx}. {hotel['name']}"
        summary += f"\n   Location: {hotel['location']}"
        summary += f"\n   Price: INR {hotel['price_per_night'] * USD_TO_INR:,.0f}/night"
        summary += f"\n   Total: INR {total_hotel * USD_TO_INR:,.0f} for {plan['days']} nights"
        summary += f"\n   Rating: {hotel['rating']}/5.0"
        summary += f"\n   Book at: {list(hotel['booking_links'].values())[0]}"
        summary += "\n"
    
    summary += f"\n{'='*60}\nACTIVITIES\n{'='*60}\n"
    
    for idx, activity in enumerate(plan['activities'], 1):
        summary += f"\n{idx}. {activity['name']}"
        summary += f"\n   Price: INR {activity['price'] * USD_TO_INR:,.0f}"
        summary += f"\n   Duration: {activity['duration']}"
        summary += f"\n   Book at: {list(activity['booking_links'].values())[0]}"
        summary += "\n"
    
    summary += f"\n{'='*60}\nDAILY ITINERARY\n{'='*60}\n"
    
    for day in plan['itinerary']:
        summary += f"\n--- DAY {day['day']}: {day['title']} ---"
        summary += "\nActivities:"
        for activity in day['activities']:
            summary += f"\n  - {activity}"
        summary += f"\nMeals: {', '.join(day['meals'])}"
        summary += f"\nNotes: {day['notes']}"
        summary += "\n"
    
    summary += f"\n{'='*60}\nIMPORTANT NOTES\n{'='*60}\n"
    summary += "\n- Book flights and hotels as early as possible for best rates"
    summary += "\n- Check visa requirements for your destination"
    summary += "\n- Purchase travel insurance"
    summary += "\n- Keep copies of important documents"
    summary += "\n- Check weather forecast before packing"
    summary += f"\n\nGenerated on: {datetime.now().strftime('%Y-%m-%d %H:%M')}"
    summary += f"\n{'='*60}\n"
    
    return summary

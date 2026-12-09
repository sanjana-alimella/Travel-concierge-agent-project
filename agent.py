import os
from dotenv import load_dotenv
from datetime import datetime, timedelta
import json

USD_TO_INR = 83.0

load_dotenv()


def get_destination_cost_factor(destination):
    """Return a destination-specific cost factor and label."""
    dest = destination.strip().lower()

    high_cost = {
        "zurich", "geneva", "oslo", "stockholm", "copenhagen", "reykjavik",
        "tokyo", "singapore", "london", "paris", "new york", "dubai", "amsterdam"
    }
    budget_friendly = {
        "bangkok", "hanoi", "ho chi minh", "bali", "goa", "jaipur", "udaipur",
        "kathmandu", "colombo", "manila", "phuket", "chiang mai", "istanbul"
    }

    if any(city in dest for city in high_cost):
        return 1.15, "High-cost destination"
    if any(city in dest for city in budget_friendly):
        return 0.85, "Budget-friendly destination"
    return 1.0, "Standard-cost destination"


def get_hotels_with_booking(destination, days, budget_range_usd, check_in_date=None):
    """Get hotel recommendations with booking links filtered by nightly budget range in USD"""
    if check_in_date is None:
        check_in_date = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
    
    check_out_date = (datetime.strptime(check_in_date, "%Y-%m-%d") + timedelta(days=days)).strftime("%Y-%m-%d")
    
    # Hotel catalog with booking links
    budget_hotels = {
        "Low": [
            {
                "name": "Budget Inn Central",
                "rating": 3.8,
                "price_per_night": 45,
                "location": "City Center",
                "amenities": ["Free WiFi", "Breakfast", "Air Conditioning"],
                "booking_links": {
                    "booking_com": f"https://www.booking.com/searchresults.html?ss={destination}&checkin={check_in_date}&checkout={check_out_date}",
                    "expedia": f"https://www.expedia.com/Hotel-Search?destination={destination}&startDate={check_in_date}&endDate={check_out_date}",
                    "hotels_com": f"https://www.hotels.com/search.do?destination={destination}&startDate={check_in_date}&endDate={check_out_date}"
                }
            },
            {
                "name": "City Hostel & Rooms",
                "rating": 4.0,
                "price_per_night": 35,
                "location": "Downtown",
                "amenities": ["Free WiFi", "Shared Kitchen", "Lounge"],
                "booking_links": {
                    "hostelworld": f"https://www.hostelworld.com/s?q={destination}&date_from={check_in_date}&date_to={check_out_date}",
                    "booking_com": f"https://www.booking.com/searchresults.html?ss={destination}&checkin={check_in_date}&checkout={check_out_date}",
                }
            }
        ],
        "Medium": [
            {
                "name": "Grand Plaza Hotel",
                "rating": 4.5,
                "price_per_night": 120,
                "location": "City Center",
                "amenities": ["Free WiFi", "Breakfast", "Pool", "Gym", "Restaurant"],
                "booking_links": {
                    "booking_com": f"https://www.booking.com/searchresults.html?ss={destination}&checkin={check_in_date}&checkout={check_out_date}",
                    "expedia": f"https://www.expedia.com/Hotel-Search?destination={destination}&startDate={check_in_date}&endDate={check_out_date}",
                    "agoda": f"https://www.agoda.com/search?city={destination}&checkIn={check_in_date}&checkOut={check_out_date}"
                }
            },
            {
                "name": "Boutique Hotel Downtown",
                "rating": 4.3,
                "price_per_night": 95,
                "location": "Historic District",
                "amenities": ["Free WiFi", "Breakfast", "Bar", "Rooftop Terrace"],
                "booking_links": {
                    "booking_com": f"https://www.booking.com/searchresults.html?ss={destination}&checkin={check_in_date}&checkout={check_out_date}",
                    "hotels_com": f"https://www.hotels.com/search.do?destination={destination}&startDate={check_in_date}&endDate={check_out_date}"
                }
            }
        ],
        "High": [
            {
                "name": "Luxury Resort & Spa",
                "rating": 5.0,
                "price_per_night": 350,
                "location": "Premium District",
                "amenities": ["Free WiFi", "All Meals", "Spa", "Pool", "Concierge", "Beach Access"],
                "booking_links": {
                    "booking_com": f"https://www.booking.com/searchresults.html?ss={destination}&checkin={check_in_date}&checkout={check_out_date}",
                    "expedia": f"https://www.expedia.com/Hotel-Search?destination={destination}&startDate={check_in_date}&endDate={check_out_date}",
                    "luxury_escapes": f"https://luxuryescapes.com/search?destination={destination}"
                }
            },
            {
                "name": "Five Star Grand Hotel",
                "rating": 4.9,
                "price_per_night": 280,
                "location": "City Center",
                "amenities": ["Free WiFi", "Breakfast", "Fine Dining", "Spa", "Butler Service"],
                "booking_links": {
                    "booking_com": f"https://www.booking.com/searchresults.html?ss={destination}&checkin={check_in_date}&checkout={check_out_date}",
                    "expedia": f"https://www.expedia.com/Hotel-Search?destination={destination}&startDate={check_in_date}&endDate={check_out_date}"
                }
            }
        ]
    }

    all_hotels = budget_hotels["Low"] + budget_hotels["Medium"] + budget_hotels["High"]
    min_usd, max_usd = budget_range_usd
    midpoint = (min_usd + max_usd) / 2

    selected = [h for h in all_hotels if min_usd <= h["price_per_night"] <= max_usd]

    # Fallback: prefer options within or below max nightly budget when exact matches are few.
    if len(selected) < 2:
        within_or_below = [h for h in all_hotels if h["price_per_night"] <= max_usd]
        pool = within_or_below if within_or_below else all_hotels
        remaining = sorted(pool, key=lambda h: abs(h["price_per_night"] - midpoint))
        for hotel in remaining:
            if hotel not in selected:
                selected.append(hotel)
            if len(selected) >= 3:
                break

    selected = sorted(selected, key=lambda h: h["price_per_night"])
    return selected[:4]


def get_flights_with_booking(destination, departure_city="Your City"):
    """Get flight options with booking links"""
    flights = [
        {
            "airline": "Multiple Airlines",
            "type": "Round Trip",
            "estimated_price": "Check live prices",
            "duration": "Varies by route",
            "booking_links": {
                "skyscanner": f"https://www.skyscanner.com/transport/flights/{departure_city.lower().replace(' ', '-')}/{destination.lower().replace(' ', '-')}",
                "kayak": f"https://www.kayak.com/flights/{departure_city},{destination}",
                "google_flights": f"https://www.google.com/travel/flights?q=flights%20to%20{destination}",
                "expedia": f"https://www.expedia.com/Flights-Search?flight-type=on&mode=search&trip=roundtrip&leg1=from:{departure_city},to:{destination}",
                "cheapflights": f"https://www.cheapflights.com/flights/{departure_city}/{destination}"
            }
        }
    ]
    return flights


def get_trains_with_booking(destination, departure_city="Your City"):
    """Get detailed train options with booking links"""
    trains = [
        {
            "operator": "High-Speed Rail",
            "company_name": "Eurostar / TGV / Renfe AVE / Frecciarossa",
            "type": "High-Speed Train",
            "estimated_price": "$80-200",
            "duration": "2-6 hours (depending on distance)",
            "features": [
                "Fast & reliable",
                "Wifi available",
                "Restaurant car",
                "City center to center",
                "Eco-friendly",
                "Comfortable seating"
            ],
            "route_examples": [
                "Paris ↔ London (Eurostar, 2:15h)",
                "Paris ↔ Amsterdam (Thalys, 3:55h)",
                "Rome ↔ Venice (Frecciarossa, 3:45h)",
                "Barcelona ↔ Madrid (AVE, 2:30h)",
                "Tokyo ↔ Kyoto (Shinkansen, 2:15h)"
            ],
            "booking_links": {
                "omio": f"https://www.omio.com/trains/{departure_city.lower().replace(' ', '-')}/{destination.lower().replace(' ', '-')}",
                "trainline": f"https://www.thetrainline.com/book/results?origin={departure_city}&destination={destination}",
                "rail_europe": f"https://www.raileurope.com/en-us/search?from={departure_city}&to={destination}",
                "trainline_eu": f"https://www.trainline.eu/search/{departure_city}/{destination}"
            }
        },
        {
            "operator": "Regional/Local Trains",
            "company_name": "Regional operators per country",
            "type": "Regional Train",
            "estimated_price": "$20-80",
            "duration": "3-8 hours",
            "features": [
                "Scenic routes",
                "More stops",
                "Budget-friendly",
                "Local experience",
                "Comfortable seating",
                "Window seats available"
            ],
            "route_examples": [
                "Prague ↔ Vienna (ÖBB, 4h)",
                "Barcelona ↔ Valencia (Renfe, 3h)",
                "Milan ↔ Naples (Trenitalia, 2.5h)",
                "Amsterdam ↔ Brussels (NS, 1:55h)",
                "Athens ↔ Thessaloniki (OSE, 4:30h)"
            ],
            "booking_links": {
                "rome2rio": f"https://www.rome2rio.com/map/{departure_city.replace(' ', '-')}/{destination.replace(' ', '-')}",
                "trainline_eu": f"https://www.trainline.eu/search/{departure_city}/{destination}",
                "omio": f"https://www.omio.com/trains/{departure_city.lower().replace(' ', '-')}/{destination.lower().replace(' ', '-')}",
                "national_railways": "https://www.seat61.com/ (Select by country)"
            }
        },
        {
            "operator": "Overnight Trains",
            "company_name": "ÖBB Nightjet / Trenitalia / Regional operators",
            "type": "Sleeper/Overnight Train",
            "estimated_price": "$50-150 (saves hotel night!)",
            "duration": "8-12 hours (overnight)",
            "features": [
                "Sleep while traveling",
                "Saves accommodation cost",
                "Private cabin options",
                "Breakfast included",
                "Shower facilities",
                "Maximum time efficiency"
            ],
            "route_examples": [
                "Vienna ↔ Berlin (12h)",
                "Rome ↔ Paris (14.5h)",
                "Barcelona ↔ Amsterdam (16h)",
                "Munich ↔ Rome (13h)",
                "Venice ↔ Vienna (7.5h)"
            ],
            "booking_links": {
                "nightjet": "https://www.nightjet.com/en/",
                "trainline_eu": f"https://www.trainline.eu/search/{departure_city}/{destination}",
                "omio": f"https://www.omio.com/trains/{departure_city.lower().replace(' ', '-')}/{destination.lower().replace(' ', '-')}",
                "rome2rio": f"https://www.rome2rio.com/map/{departure_city.replace(' ', '-')}/{destination.replace(' ', '-')}"
            }
        }
    ]
    return trains


def get_buses_with_booking(destination, departure_city="Your City"):
    """Get detailed bus options with booking links"""
    buses = [
        {
            "operator": "FlixBus",
            "coverage": "Europe, USA, Brazil, Argentina",
            "type": "Long-Distance Bus",
            "estimated_price": "$10-50",
            "duration": "Varies (longer than trains)",
            "features": [
                "Free WiFi",
                "Power outlets",
                "Onboard toilet",
                "Frequent departures",
                "Most affordable",
                "Large network"
            ],
            "route_examples": [
                "Berlin ↔ Paris ($15-45, 16h)",
                "Amsterdam ↔ Barcelona ($20-60, 22h)",
                "London ↔ Paris ($10-30, 8.5h)",
                "Vienna ↔ Prague ($10-25, 5h)",
                "Rome ↔ Naples ($5-15, 2.5h)"
            ],
            "booking_links": {
                "flixbus": f"https://www.flixbus.com/bus-routes/{departure_city.lower().replace(' ', '-')}/{destination.lower().replace(' ', '-')}",
                "flixbus_main": "https://www.flixbus.com/",
                "app": "Download FlixBus mobile app for best deals"
            }
        },
        {
            "operator": "BlaBlaCar",
            "coverage": "Europe, Central Asia, Latin America",
            "type": "Rideshare / Carpooling",
            "estimated_price": "$15-60",
            "duration": "Similar to buses",
            "features": [
                "Social atmosphere",
                "Share driving",
                "Personal interaction",
                "Often cheaper",
                "Direct routes",
                "Flexible stops"
            ],
            "route_examples": [
                "London ↔ Paris ($25-45)",
                "Paris ↔ Amsterdam ($20-40)",
                "Berlin ↔ Prague ($15-30)",
                "Barcelona ↔ Madrid ($20-50)",
                "Rome ↔ Florence ($15-25)"
            ],
            "booking_links": {
                "blablacar": f"https://www.blablacar.com/search?from={departure_city}&to={destination}",
                "blablacar_main": "https://www.blablacar.com/",
                "app": "Available on iOS & Android"
            }
        },
        {
            "operator": "Greyhound / Megabus",
            "coverage": "USA, Canada",
            "type": "Long-Distance Bus",
            "estimated_price": "$15-80",
            "duration": "Varies by distance",
            "features": [
                "Extensive North American network",
                "WiFi on board",
                "Rest stops included",
                "Affordable travel",
                "Multiple daily departures",
                "Group discounts available"
            ],
            "route_examples": [
                "New York ↔ Boston ($15-40, 4h)",
                "Los Angeles ↔ San Francisco ($25-60, 8h)",
                "Chicago ↔ Milwaukee ($10-25, 2h)",
                "Washington DC ↔ Philadelphia ($15-35, 2h)",
                "Dallas ↔ Houston ($20-50, 4h)"
            ],
            "booking_links": {
                "greyhound": "https://www.greyhound.com/en/ecommerce/schedule",
                "megabus": "https://us.megabus.com/",
                "busbud": "https://www.busbud.com/ (Compare all options)"
            }
        },
        {
            "operator": "Coach.co.uk / National Express",
            "coverage": "United Kingdom",
            "type": "Long-Distance Bus",
            "estimated_price": "$10-40",
            "duration": "Varies",
            "features": [
                "Best for UK travel",
                "Extensive UK network",
                "WiFi available",
                "Comfort seating",
                "Student discounts",
                "Group bookings"
            ],
            "route_examples": [
                "London ↔ Edinburgh ($20-40, 8h)",
                "London ↔ Manchester ($10-25, 4h)",
                "London ↔ Bristol ($8-20, 2.5h)",
                "Edinburgh ↔ Glasgow ($10-20, 1.5h)",
                "Liverpool ↔ London ($12-30, 4.5h)"
            ],
            "booking_links": {
                "coach": "https://www.coach.co.uk/",
                "national_express": "https://www.nationalexpress.com/en/",
                "citymapper": "https://citymapper.com/ (For London)"
            }
        },
        {
            "operator": "Overnight / Premium Buses",
            "company_name": "Premium Coach Services",
            "type": "Sleeper Bus / Premium Coach",
            "estimated_price": "$50-150 (saves hotel!)",
            "duration": "8-14 hours overnight",
            "features": [
                "Sleeper seats/beds",
                "Privacy curtains",
                "Saves hotel night",
                "Luxury amenities",
                "Power outlets",
                "WiFi included",
                "Bathroom facilities"
            ],
            "route_examples": [
                "Paris ↔ Barcelona (overnight)",
                "London ↔ Amsterdam (overnight)",
                "Prague ↔ Vienna (overnight)",
                "Milan ↔ Vienna (overnight)",
                "Berlin ↔ Paris (overnight)"
            ],
            "booking_links": {
                "omio_bus": f"https://www.omio.com/buses/{departure_city.lower().replace(' ', '-')}/{destination.lower().replace(' ', '-')}",
                "busbud": "https://www.busbud.com/en/bus-schedules-results",
                "rome2rio": f"https://www.rome2rio.com/map/{departure_city.replace(' ', '-')}/{destination.replace(' ', '-')}"
            }
        },
        {
            "operator": "Multi-Platform Search",
            "company_name": "BusBud / GoEuro / Omio",
            "type": "Bus Comparison Engine",
            "estimated_price": "Compare all options",
            "duration": "Let system find best",
            "features": [
                "Compare all bus operators",
                "Real-time pricing",
                "Filter by time/price",
                "Customer reviews",
                "Instant booking",
                "Mobile tickets"
            ],
            "route_examples": [
                "See all available buses for any route",
                "Filter by departure time",
                "Compare prices across operators",
                "Read passenger reviews",
                "Book with confidence"
            ],
            "booking_links": {
                "busbud": "https://www.busbud.com/",
                "omio": "https://www.omio.com/buses",
                "rome2rio": "https://www.rome2rio.com/",
                "goeuro": "https://goeurope.com/"
            }
        }
    ]
    return buses


def get_local_transport(destination):
    """Get local transportation options in destination"""
    local_transport = {
        "public_transit": {
            "types": ["Metro/Subway", "Local buses", "Trams", "City trains"],
            "cost": "$2-5 per ride",
            "passes": "Daily/weekly passes available",
            "booking_links": {
                "google_maps": f"https://www.google.com/maps/dir//{destination}",
                "citymapper": f"https://citymapper.com/{destination.lower().replace(' ', '-')}",
                "moovit": f"https://moovitapp.com/"
            }
        },
        "rideshare": {
            "services": ["Uber", "Lyft", "Local taxi apps"],
            "cost": "Varies by distance",
            "tips": "Compare prices between apps",
            "booking_links": {
                "uber": "https://www.uber.com/",
                "lyft": "https://www.lyft.com/",
                "bolt": "https://bolt.eu/"
            }
        },
        "rentals": {
            "options": ["Car rental", "Bike rental", "Scooter rental"],
            "cost": "$30-100 per day",
            "booking_links": {
                "rentalcars": f"https://www.rentalcars.com/SearchResults.do?city={destination}",
                "kayak_cars": f"https://www.kayak.com/cars/{destination}",
                "enterprise": "https://www.enterprise.com/",
                "bike_rental": f"https://www.google.com/search?q=bike+rental+{destination.replace(' ', '+')}"
            }
        }
    }
    return local_transport


def get_activities_with_booking(destination, interests, max_activity_price=None):
    """Get activities with booking options filtered by budget when provided"""
    activities = []
    
    interest_activities = {
        "Adventure": [
            {"name": "Adventure Sports Package", "price": 80, "duration": "4 hours"},
            {"name": "Hiking & Trekking Tour", "price": 60, "duration": "Full day"}
        ],
        "Food": [
            {"name": "Food Walking Tour", "price": 50, "duration": "3 hours"},
            {"name": "Cooking Class", "price": 75, "duration": "4 hours"}
        ],
        "Shopping": [
            {"name": "Shopping District Tour", "price": 30, "duration": "3 hours"},
            {"name": "Local Market Experience", "price": 25, "duration": "2 hours"}
        ],
        "Nature": [
            {"name": "Nature & Wildlife Tour", "price": 70, "duration": "Full day"},
            {"name": "Botanical Garden Visit", "price": 20, "duration": "2 hours"}
        ],
        "Culture": [
            {"name": "Cultural Heritage Tour", "price": 55, "duration": "Half day"},
            {"name": "Museum & Art Gallery Pass", "price": 40, "duration": "Flexible"}
        ],
        "Relaxation": [
            {"name": "Spa & Wellness Package", "price": 100, "duration": "3 hours"},
            {"name": "Beach Day Experience", "price": 45, "duration": "Full day"}
        ]
    }
    
    for interest, acts in interest_activities.items():
        if interest in interests:
            for act in acts:
                act["booking_links"] = {
                    "viator": f"https://www.viator.com/searchResults/all?text={destination}%20{act['name'].replace(' ', '%20')}",
                    "getyourguide": f"https://www.getyourguide.com/s/?q={destination}%20{act['name'].replace(' ', '%20')}",
                    "tripadvisor": f"https://www.tripadvisor.com/Search?q={destination}%20{act['name'].replace(' ', '%20')}"
                }
                if max_activity_price is None or act["price"] <= max_activity_price:
                    activities.append(act)

    if not activities:
        # Fallback low-cost options when selected budget is tight.
        activities = [
            {
                "name": "Self-Guided Walking Tour",
                "price": 10,
                "duration": "2 hours",
                "booking_links": {
                    "tripadvisor": f"https://www.tripadvisor.com/Search?q={destination}%20walking%20tour",
                    "google_maps": f"https://www.google.com/maps/search/walking+tour+{destination.replace(' ', '+')}"
                }
            },
            {
                "name": "Public Park & Landmark Visit",
                "price": 5,
                "duration": "1-2 hours",
                "booking_links": {
                    "google_maps": f"https://www.google.com/maps/search/parks+in+{destination.replace(' ', '+')}",
                    "tripadvisor": f"https://www.tripadvisor.com/Search?q={destination}%20parks"
                }
            }
        ]
    
    return activities


def create_daily_itinerary(destination, days, interests, activities):
    """Create a day-by-day itinerary"""
    itinerary = []
    
    for day in range(1, days + 1):
        if day == 1:
            day_plan = {
                "day": day,
                "title": "Arrival & City Orientation",
                "activities": [
                    "Check-in to hotel",
                    "Explore nearby area",
                    "Welcome dinner at local restaurant"
                ],
                "meals": ["Dinner"],
                "notes": "Rest and adjust to new timezone"
            }
        elif day == days:
            day_plan = {
                "day": day,
                "title": "Departure Day",
                "activities": [
                    "Final breakfast",
                    "Last-minute shopping",
                    "Check-out and airport transfer"
                ],
                "meals": ["Breakfast"],
                "notes": "Keep some local currency for airport"
            }
        else:
            # Distribute activities across days
            day_activities = activities[(day-2) % len(activities)] if activities else {"name": "Sightseeing"}
            day_plan = {
                "day": day,
                "title": f"Day {day} - {interests.split(',')[0] if ',' in interests else interests} Experience",
                "activities": [
                    day_activities.get("name", "City exploration"),
                    "Lunch at local restaurant",
                    "Free time for exploration",
                    "Dinner"
                ],
                "meals": ["Breakfast", "Lunch", "Dinner"],
                "notes": "Stay hydrated and wear comfortable shoes"
            }
        
        itinerary.append(day_plan)
    
    return itinerary


def travel_agent(destination, days, budget_range_inr, interests, check_in_date=None, departure_city="Your City"):
    """Enhanced travel agent with comprehensive booking options and total-budget range control"""
    min_inr, max_inr = budget_range_inr
    min_total_usd = max(20, min_inr / USD_TO_INR)
    max_total_usd = max(min_total_usd, max_inr / USD_TO_INR)
    selected_span_usd = max_total_usd - min_total_usd

    destination_factor, destination_tier = get_destination_cost_factor(destination)

    # Keep estimation below selected max budget while varying by destination cost level.
    destination_ratio = 0.55 + ((destination_factor - 1.0) * 0.9)
    day_adjustment = min(0.10, days * 0.005)
    destination_ratio = max(0.40, min(0.92, destination_ratio + day_adjustment))

    planned_total_max = min_total_usd + (selected_span_usd * destination_ratio)
    planned_total_max = max(min_total_usd, min(planned_total_max, max_total_usd * 0.95))
    planned_total_min = max(min_total_usd, planned_total_max * 0.82)

    # Derive a nightly hotel range from destination-adjusted planned totals.
    hotel_nightly_min = max(20, (planned_total_min * 0.45) / days)
    hotel_nightly_max = max(hotel_nightly_min, (planned_total_max * 0.55) / days)
    budget_range_usd = (hotel_nightly_min, hotel_nightly_max)
    
    # Get all booking information
    hotels = get_hotels_with_booking(destination, days, budget_range_usd, check_in_date)
    flights = get_flights_with_booking(destination, departure_city)
    trains = get_trains_with_booking(destination, departure_city)
    buses = get_buses_with_booking(destination, departure_city)
    local_transport = get_local_transport(destination)
    activity_price_cap = max(12, ((max_total_usd * 0.14) / max(1, min(days, 3))))
    activities = get_activities_with_booking(destination, interests, max_activity_price=activity_price_cap)
    itinerary = create_daily_itinerary(destination, days, interests, activities)
    
    # Build category splits that sum exactly to planned totals.
    hotel_total_min = planned_total_min * 0.45
    activities_min = planned_total_min * 0.10
    intercity_min = planned_total_min * 0.15
    local_transport_min = planned_total_min * 0.10
    food_min = planned_total_min - (hotel_total_min + activities_min + intercity_min + local_transport_min)

    hotel_total_max = planned_total_max * 0.55
    activities_max = planned_total_max * 0.12
    intercity_max = planned_total_max * 0.15
    local_transport_max = planned_total_max * 0.08
    food_max = planned_total_max - (hotel_total_max + activities_max + intercity_max + local_transport_max)

    # Intercity options (choose one mode; not additive)
    flight_option_min = intercity_min * 1.10
    flight_option_max = intercity_max * 1.50
    train_option_min = intercity_min * 0.70
    train_option_max = intercity_max * 1.00
    bus_option_min = intercity_min * 0.40
    bus_option_max = intercity_max * 0.70

    total_estimated_min = planned_total_min
    total_estimated_max = planned_total_max
    total_estimated = (total_estimated_min + total_estimated_max) / 2

    cheapest_hotel = min(hotels, key=lambda h: h["price_per_night"]) if hotels else None
    sorted_activities = sorted(activities, key=lambda a: a["price"])
    
    return {
        "destination": destination,
        "days": days,
        "budget": f"INR {min_inr:,.0f} - INR {max_inr:,.0f} total trip budget",
        "budget_range_inr": [min_inr, max_inr],
        "destination_tier": destination_tier,
        "destination_factor": destination_factor,
        "selected_budget_max": max_total_usd,
        "interests": interests,
        "departure_city": departure_city,
        "hotels": hotels,
        "flights": flights,
        "trains": trains,
        "buses": buses,
        "local_transport": local_transport,
        "activities": activities,
        "itinerary": itinerary,
        "hotel_total_min": hotel_total_min,
        "hotel_total_max": hotel_total_max,
        "activities_estimate_min": activities_min,
        "activities_estimate_max": activities_max,
        "intercity_estimate_min": intercity_min,
        "intercity_estimate_max": intercity_max,
        "local_transport_estimate_min": local_transport_min,
        "local_transport_estimate_max": local_transport_max,
        "food_estimate_min": food_min,
        "food_estimate_max": food_max,
        "flight_option_min": flight_option_min,
        "flight_option_max": flight_option_max,
        "train_option_min": train_option_min,
        "train_option_max": train_option_max,
        "bus_option_min": bus_option_min,
        "bus_option_max": bus_option_max,
        "budget_friendly_hotel": cheapest_hotel,
        "budget_friendly_activities": sorted_activities[:3],
        "estimated_total_min": total_estimated_min,
        "estimated_total_max": total_estimated_max,
        "estimated_total": total_estimated,
        "check_in_date": check_in_date or (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
    }

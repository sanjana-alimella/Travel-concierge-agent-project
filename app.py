import streamlit as st
from agent import travel_agent
from utils import validate_input
from datetime import datetime, timedelta
import re

USD_TO_INR = 83.0


def format_inr(amount):
    return f"INR {amount:,.0f}"


def usd_number_to_inr(amount):
    return amount * USD_TO_INR


def usd_text_to_inr(text):
    if not isinstance(text, str):
        return text

    def replace_range(match):
        low = int(match.group(1))
        high = int(match.group(2))
        return f"INR {usd_number_to_inr(low):,.0f}-{usd_number_to_inr(high):,.0f}"

    def replace_single(match):
        value = int(match.group(1))
        return f"INR {usd_number_to_inr(value):,.0f}"

    updated = re.sub(r"\$(\d+)\s*-\s*\$(\d+)", replace_range, text)
    updated = re.sub(r"\$(\d+)\s*-\s*(\d+)", replace_range, updated)
    updated = re.sub(r"\$(\d+)", replace_single, updated)
    return updated

st.set_page_config(
    page_title="Travel Concierge Agent with Booking", 
    layout="wide",
    page_icon="🧳"
)

# Custom CSS
st.markdown("""
    <style>
    .booking-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .hotel-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .activity-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 5px;
        padding: 10px 20px;
        border: none;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if "travel_plan" not in st.session_state:
    st.session_state.travel_plan = None

# Header
st.title("🧳 AI Travel Concierge Agent")
st.markdown("### Complete Trip Planning with Real Booking Options")
st.markdown("---")

# Sidebar for inputs
with st.sidebar:
    st.header("✈️ Plan Your Trip")
    
    destination = st.text_input("📍 Destination", placeholder="e.g., Paris, Tokyo, Bali")
    
    col1, col2 = st.columns(2)
    with col1:
        days = st.number_input("🗓 Days", min_value=1, max_value=30, value=5)
    with col2:
        st.caption("💰 Total Trip Budget")

    budget_range_inr = st.slider(
        "Select total budget range in INR",
        min_value=2000,
        max_value=600000,
        value=(2000, 120000),
        step=1000,
        help="The full trip plan (hotels, activities, transport, food) is optimized to stay within this total range."
    )
    st.caption(f"Selected total: {format_inr(budget_range_inr[0])} - {format_inr(budget_range_inr[1])}")
    
    # Date picker
    min_date = datetime.now() + timedelta(days=1)
    check_in = st.date_input("📅 Check-in Date", min_value=min_date, value=min_date + timedelta(days=30))
    
    interests = st.multiselect(
        "❤️ Your Interests",
        ["Adventure", "Food", "Shopping", "Nature", "Culture", "Relaxation"],
        default=["Culture"]
    )
    
    departure_city = st.text_input("🛫 Departure City", value="New York", help="Your starting point for flights")
    
    st.markdown("---")
    
    if st.button("🚀 Generate Complete Travel Plan", type="primary", use_container_width=True):
        if validate_input(destination) and interests:
            with st.spinner("✨ Creating your personalized travel plan with bookings..."):
                plan = travel_agent(
                    destination, 
                    days, 
                    budget_range_inr,
                    ", ".join(interests),
                    check_in.strftime("%Y-%m-%d"),
                    departure_city
                )
                st.session_state.travel_plan = plan
                st.session_state.departure_city = departure_city
            st.success("✅ Your travel plan is ready!")
        else:
            st.error("❌ Please fill all details correctly")
    
    if st.button("🔄 Clear Plan", use_container_width=True):
        st.session_state.travel_plan = None
        st.rerun()

# Main content area
if st.session_state.travel_plan:
    plan = st.session_state.travel_plan
    
    # Overview
    st.header(f"🌍 Your Trip to {plan['destination']}")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Duration", f"{plan['days']} days")
    with col2:
        st.metric("Budget Level", plan['budget'])
    with col3:
        st.metric("Check-in", plan['check_in_date'])
    with col4:
        st.metric(
            "Planned Total Cost",
            f"{format_inr(usd_number_to_inr(plan['estimated_total_min']))} - {format_inr(usd_number_to_inr(plan['estimated_total_max']))}"
        )

    selected_max_inr = plan['budget_range_inr'][1]
    planned_max_inr = usd_number_to_inr(plan['estimated_total_max'])
    saved_vs_cap = max(0, selected_max_inr - planned_max_inr)
    st.success(
        f"Estimated max is below your selected budget cap by about {format_inr(saved_vs_cap)}."
    )
    st.caption(f"Destination pricing profile: {plan.get('destination_tier', 'Standard-cost destination')}")
    
    st.markdown("---")
    
    # Tabs for different sections
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["🚗 All Transport", "🏨 Hotels", "🎯 Activities", "📅 Itinerary", "🚇 Local Transport"])
    
    # ALL TRANSPORT TAB
    with tab1:
        st.subheader("🚗 Complete Transportation Options")
        st.info(f"🛫 Travel options from **{plan.get('departure_city', 'Your City')}** to **{plan['destination']}**")
        
        # Create sub-tabs for different transport modes
        transport_tab1, transport_tab2, transport_tab3 = st.tabs(["✈️ Flights", "🚆 Trains", "🚌 Buses"])
        
        # FLIGHTS SUB-TAB
        with transport_tab1:
            st.markdown("### ✈️ Flight Options")
            st.info("⚡ Fastest option - Book early for best prices")
            
            for flight in plan['flights']:
                with st.container():
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        st.markdown(f"#### {flight['airline']}")
                        st.write(f"**Type:** {flight['type']}")
                        st.write(f"**Price:** {usd_text_to_inr(flight['estimated_price'])}")
                        st.write(f"**Duration:** {flight.get('duration', 'Varies by route')}")
                    
                    with col2:
                        st.markdown("##### 🔗 Book Flights:")
                        for platform, link in flight['booking_links'].items():
                            st.link_button(
                                f"📱 {platform.replace('_', ' ').title()}",
                                link,
                                use_container_width=True
                            )
                    
                    st.markdown("---")
        
        # TRAINS SUB-TAB
        with transport_tab2:
            st.markdown("### 🚆 Train Options")
            st.info("🌟 Scenic & comfortable - Eco-friendly travel option - Perfect for mid-distance travel")
            
            for idx, train in enumerate(plan['trains'], 1):
                with st.expander(f"🚆 {train['operator']} - {usd_text_to_inr(train['estimated_price'])}", expanded=(idx==1)):
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        st.markdown(f"#### {train['operator']}")
                        st.write(f"**Operator:** {train.get('company_name', train['operator'])}")
                        st.write(f"**Type:** {train['type']}")
                        st.write(f"**Price Range:** {usd_text_to_inr(train['estimated_price'])}")
                        st.write(f"**Travel Time:** {train.get('duration', 'Varies by route')}")
                        
                        st.markdown("**✨ Features:**")
                        for feature in train.get('features', []):
                            st.write(f"  • {feature}")
                        
                        st.markdown("**🗺️ Popular Routes:**")
                        for route in train.get('route_examples', []):
                            st.write(f"  • {usd_text_to_inr(route)}")
                    
                    with col2:
                        st.markdown("##### 🔗 Book Now:")
                        for platform, link in train['booking_links'].items():
                            st.link_button(
                                f"🚆 {platform.replace('_', ' ').title()}",
                                link,
                                use_container_width=True
                            )
                    
                    st.success(f"💡 Tip: Book early for {train['operator']} to get the best rates!")
                    st.markdown("---")
        
        # BUSES SUB-TAB
        with transport_tab3:
            st.markdown("### 🚌 Bus Options")
            st.info("💰 Most economical & sustainable - Perfect for budget-conscious travelers")
            
            for idx, bus in enumerate(plan['buses'], 1):
                with st.expander(f"🚌 {bus['operator']} - {usd_text_to_inr(bus['estimated_price'])}", expanded=(idx==1)):
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        st.markdown(f"#### {bus['operator']}")
                        st.write(f"**Coverage:** {bus.get('coverage', 'Check website')}")
                        st.write(f"**Type:** {bus['type']}")
                        st.write(f"**Price Range:** {usd_text_to_inr(bus['estimated_price'])}")
                        st.write(f"**Travel Time:** {bus.get('duration', 'Check schedules')}")
                        
                        st.markdown("**✨ Features:**")
                        for feature in bus.get('features', []):
                            st.write(f"  • {feature}")
                        
                        st.markdown("**🗺️ Popular Routes & Prices:**")
                        for route in bus.get('route_examples', []):
                            st.write(f"  • {usd_text_to_inr(route)}")
                    
                    with col2:
                        st.markdown("##### 🔗 Book Now:")
                        for platform, link in bus['booking_links'].items():
                            st.link_button(
                                f"🚌 {platform.replace('_', ' ').title()}",
                                link,
                                use_container_width=True
                            )
                    
                    if "Overnight" in bus['operator'] or "Premium" in bus['operator']:
                        st.success("💡 Tip: Overnight buses save hotel nights! Great value for money!")
                    else:
                        st.success(f"💡 Tip: Book in advance on {bus['operator']} for better prices!")
                    st.markdown("---")
        
        # Transport comparison
        st.markdown("---")
        st.markdown("### 📊 Quick Comparison")
        
        comparison_col1, comparison_col2, comparison_col3 = st.columns(3)
        
        with comparison_col1:
            st.markdown("""
            **✈️ Flights**
            - ⏱️ **Speed:** Fastest
            - 💰 **Cost Level:** High
            - 🌍 **Best for:** Long distances
            - ✅ **Pros:** Quick, efficient
            - ❌ **Cons:** Airport hassle
            """)
        
        with comparison_col2:
            st.markdown("""
            **🚆 Trains**
            - ⏱️ **Speed:** Moderate
            - 💰 **Cost Level:** Medium
            - 🌍 **Best for:** Mid distances
            - ✅ **Pros:** Scenic, city-center
            - ❌ **Cons:** Limited routes
            """)
        
        with comparison_col3:
            st.markdown("""
            **🚌 Buses**
            - ⏱️ **Speed:** Slower
            - 💰 **Cost Level:** Low
            - 🌍 **Best for:** Budget travel
            - ✅ **Pros:** Very cheap, WiFi
            - ❌ **Cons:** Takes longer
            """)
    
    # HOTELS TAB
    with tab2:
        st.subheader("🏨 Hotel Recommendations")
        st.info(f"📍 Found {len(plan['hotels'])} hotels in {plan['destination']} matching your **{plan['budget']}** budget")
        
        for idx, hotel in enumerate(plan['hotels'], 1):
            with st.expander(f"🏨 {hotel['name']} - {'⭐' * int(hotel['rating'])} ({hotel['rating']})"):
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.markdown(f"### {hotel['name']}")
                    st.write(f"**📍 Location:** {hotel['location']}")
                    st.write(f"**💰 Price:** {format_inr(usd_number_to_inr(hotel['price_per_night']))}/night")
                    st.write(f"**📅 Total Cost:** {format_inr(usd_number_to_inr(hotel['price_per_night'] * plan['days']))} for {plan['days']} nights")
                    st.write(f"**⭐ Rating:** {hotel['rating']}/5.0")
                    
                    st.markdown("**✨ Amenities:**")
                    amenities_text = " • ".join(hotel['amenities'])
                    st.write(amenities_text)
                
                with col2:
                    st.markdown("#### 🔗 Book This Hotel:")
                    for platform, link in hotel['booking_links'].items():
                        st.link_button(
                            platform.replace('_', ' ').title(),
                            link,
                            use_container_width=True,
                            type="primary"
                        )
                
                st.success(f"💡 Tip: Book early for {plan['destination']} to get the best rates!")
    
    # ACTIVITIES TAB
    with tab3:
        st.subheader("🎯 Activities & Experiences")
        st.info(f"🎭 Found {len(plan['activities'])} activities based on your interests: **{plan['interests']}**")
        
        if plan['activities']:
            for idx, activity in enumerate(plan['activities'], 1):
                with st.expander(f"🎯 {activity['name']} - {format_inr(usd_number_to_inr(activity['price']))}"):
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        st.markdown(f"### {activity['name']}")
                        st.write(f"**💰 Price:** {format_inr(usd_number_to_inr(activity['price']))} per person")
                        st.write(f"**⏱️ Duration:** {activity['duration']}")
                        st.write(f"**📝 Description:** Experience the best of {plan['destination']}")
                    
                    with col2:
                        st.markdown("#### 🔗 Book Activity:")
                        for platform, link in activity['booking_links'].items():
                            st.link_button(
                                platform.title(),
                                link,
                                use_container_width=True,
                                type="secondary"
                            )
        else:
            st.warning("No activities found. Try selecting different interests!")
    
    # ITINERARY TAB
    with tab4:
        st.subheader("📅 Day-by-Day Itinerary")
        st.info(f"🗓️ Complete {plan['days']}-day itinerary for your trip")
        
        for day_plan in plan['itinerary']:
            with st.expander(f"📆 Day {day_plan['day']}: {day_plan['title']}", expanded=(day_plan['day']==1)):
                st.markdown(f"### Day {day_plan['day']}")
                st.markdown(f"**Theme:** {day_plan['title']}")
                
                st.markdown("**🎯 Activities:**")
                for activity in day_plan['activities']:
                    st.write(f"  • {activity}")
                
                st.markdown(f"**🍽️ Meals Included:** {', '.join(day_plan['meals'])}")
                st.info(f"💡 {day_plan['notes']}")
    
    # LOCAL TRANSPORT TAB
    with tab5:
        st.subheader("🚇 Local Transportation in " + plan['destination'])
        st.info("🗺️ Getting around your destination")
        
        local_trans = plan.get('local_transport', {})
        
        # Public Transit
        if 'public_transit' in local_trans:
            with st.expander("🚇 Public Transit (Metro, Buses, Trams)", expanded=True):
                pt = local_trans['public_transit']
                
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.markdown("#### 🚇 Public Transportation")
                    st.write(f"**Types Available:** {', '.join(pt.get('types', []))}")
                    st.write(f"**Typical Cost:** {usd_text_to_inr(pt.get('cost', 'Varies'))}")
                    st.write(f"**Passes:** {pt.get('passes', 'Available')}")
                    st.success("💡 Most economical for frequent travel. Download transport apps before arrival!")
                
                with col2:
                    st.markdown("##### 🔗 Plan Routes:")
                    for platform, link in pt.get('booking_links', {}).items():
                        st.link_button(
                            f"🗺️ {platform.replace('_', ' ').title()}",
                            link,
                            use_container_width=True
                        )
                
                st.markdown("---")
        
        # Rideshare
        if 'rideshare' in local_trans:
            with st.expander("🚗 Rideshare & Taxis"):
                rs = local_trans['rideshare']
                
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.markdown("#### 🚗 Rideshare Services")
                    st.write(f"**Services:** {', '.join(rs.get('services', []))}")
                    st.write(f"**Cost:** {usd_text_to_inr(rs.get('cost', 'Varies by distance'))}")
                    st.write(f"**Tip:** {rs.get('tips', 'Compare prices between apps')}")
                    st.info("💡 More convenient than public transit, especially late night or with luggage")
                
                with col2:
                    st.markdown("##### 🔗 Download Apps:")
                    for platform, link in rs.get('booking_links', {}).items():
                        st.link_button(
                            f"📱 {platform.title()}",
                            link,
                            use_container_width=True
                        )
                
                st.markdown("---")
        
        # Rentals
        if 'rentals' in local_trans:
            with st.expander("🚲 Car, Bike & Scooter Rentals"):
                rn = local_trans['rentals']
                
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.markdown("#### 🚲 Rental Options")
                    st.write(f"**Options:** {', '.join(rn.get('options', []))}")
                    st.write(f"**Typical Cost:** {usd_text_to_inr(rn.get('cost', 'Varies'))}")
                    st.success("💡 Great for exploring at your own pace. Check parking availability and costs!")
                
                with col2:
                    st.markdown("##### 🔗 Book Rentals:")
                    for platform, link in rn.get('booking_links', {}).items():
                        st.link_button(
                            f"🚗 {platform.replace('_', ' ').title()}",
                            link,
                            use_container_width=True
                        )
                
                st.markdown("---")
        
        # Local Transport Tips
        st.markdown("### 💡 Local Transport Tips")
        tips_col1, tips_col2 = st.columns(2)
        
        with tips_col1:
            st.markdown("""
            **🎫 Saving Money:**
            - Buy multi-day passes for public transit
            - Use rideshare during off-peak hours
            - Walk when possible - great way to explore!
            - Download local transport apps before arrival
            """)
        
        with tips_col2:
            st.markdown("""
            **⚠️ Important Notes:**
            - Check if you need licenses for rentals
            - Always validate transit tickets
            - Keep small change for tickets/tips
            - Download offline maps (Google Maps)
            """)
    
    # Summary and Download
    st.markdown("---")
    st.subheader("📋 Trip Summary")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 💰 Budget Breakdown")
        hotel_min = plan.get("hotel_total_min", 0)
        hotel_max = plan.get("hotel_total_max", 0)
        activities_min = plan.get("activities_estimate_min", 0)
        activities_max = plan.get("activities_estimate_max", 0)
        intercity_min = plan.get("intercity_estimate_min", 0)
        intercity_max = plan.get("intercity_estimate_max", 0)
        local_min = plan.get("local_transport_estimate_min", 0)
        local_max = plan.get("local_transport_estimate_max", 0)
        food_min = plan.get("food_estimate_min", 0)
        food_max = plan.get("food_estimate_max", 0)
        flight_min = plan.get("flight_option_min", 0)
        flight_max = plan.get("flight_option_max", 0)
        train_min = plan.get("train_option_min", 0)
        train_max = plan.get("train_option_max", 0)
        bus_min = plan.get("bus_option_min", 0)
        bus_max = plan.get("bus_option_max", 0)
        
        st.write(f"**Hotels:** {format_inr(usd_number_to_inr(hotel_min))} - {format_inr(usd_number_to_inr(hotel_max))}")
        st.write(f"**Activities:** {format_inr(usd_number_to_inr(activities_min))} - {format_inr(usd_number_to_inr(activities_max))}")
        st.write(f"**Intercity Transport (est.):** {format_inr(usd_number_to_inr(intercity_min))} - {format_inr(usd_number_to_inr(intercity_max))}")
        st.write(f"**Local Transport (est.):** {format_inr(usd_number_to_inr(local_min))} - {format_inr(usd_number_to_inr(local_max))}")
        st.write(f"**Food (est.):** {format_inr(usd_number_to_inr(food_min))} - {format_inr(usd_number_to_inr(food_max))}")
        st.markdown("**Mode-wise Intercity Cost Options**")
        st.write(f"• Flight option: {format_inr(usd_number_to_inr(flight_min))} - {format_inr(usd_number_to_inr(flight_max))}")
        st.write(f"• Train option: {format_inr(usd_number_to_inr(train_min))} - {format_inr(usd_number_to_inr(train_max))}")
        st.write(f"• Bus option: {format_inr(usd_number_to_inr(bus_min))} - {format_inr(usd_number_to_inr(bus_max))}")
        st.markdown(
            f"### **Total: {format_inr(usd_number_to_inr(plan['estimated_total_min']))} - {format_inr(usd_number_to_inr(plan['estimated_total_max']))}**"
        )
    
    with col2:
        st.markdown("### 📝 Quick Links")
        st.markdown(f"- **Selected Total Budget:** {format_inr(plan['budget_range_inr'][0])} - {format_inr(plan['budget_range_inr'][1])}")
        st.markdown(f"- **Destination:** {plan['destination']}")
        st.markdown(f"- **Duration:** {plan['days']} days")
        st.markdown(f"- **Check-in:** {plan['check_in_date']}")
        st.markdown(f"- **Hotels:** {len(plan['hotels'])} options")
        st.markdown(f"- **Activities:** {len(plan['activities'])} experiences")

        st.markdown("### 💡 Budget-Friendly Picks")
        budget_hotel = plan.get("budget_friendly_hotel")
        if budget_hotel:
            st.markdown(
                f"- **Best-value hotel:** {budget_hotel['name']} ({format_inr(usd_number_to_inr(budget_hotel['price_per_night']))}/night)"
            )
        for act in plan.get("budget_friendly_activities", [])[:2]:
            st.markdown(
                f"- **Affordable activity:** {act['name']} ({format_inr(usd_number_to_inr(act['price']))})"
            )

    st.info("Recommendations are filtered to fit your selected total budget range.")
    
    # Export options
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Create downloadable text summary
        summary_text = f"""
TRAVEL PLAN: {plan['destination']}
{'='*50}

TRIP DETAILS:
- Duration: {plan['days']} days
- Check-in: {plan['check_in_date']}
- Budget: {plan['budget']}
- Interests: {plan['interests']}
- Estimated Cost: {format_inr(usd_number_to_inr(plan['estimated_total_min']))} - {format_inr(usd_number_to_inr(plan['estimated_total_max']))}

COST BREAKDOWN:
- Hotels: {format_inr(usd_number_to_inr(plan.get('hotel_total_min', 0)))} - {format_inr(usd_number_to_inr(plan.get('hotel_total_max', 0)))}
- Activities: {format_inr(usd_number_to_inr(plan.get('activities_estimate_min', 0)))} - {format_inr(usd_number_to_inr(plan.get('activities_estimate_max', 0)))}
- Intercity Transport: {format_inr(usd_number_to_inr(plan.get('intercity_estimate_min', 0)))} - {format_inr(usd_number_to_inr(plan.get('intercity_estimate_max', 0)))}
- Local Transport: {format_inr(usd_number_to_inr(plan.get('local_transport_estimate_min', 0)))} - {format_inr(usd_number_to_inr(plan.get('local_transport_estimate_max', 0)))}
- Food: {format_inr(usd_number_to_inr(plan.get('food_estimate_min', 0)))} - {format_inr(usd_number_to_inr(plan.get('food_estimate_max', 0)))}

MODE OPTIONS (INTERCITY):
- Flight: {format_inr(usd_number_to_inr(plan.get('flight_option_min', 0)))} - {format_inr(usd_number_to_inr(plan.get('flight_option_max', 0)))}
- Train: {format_inr(usd_number_to_inr(plan.get('train_option_min', 0)))} - {format_inr(usd_number_to_inr(plan.get('train_option_max', 0)))}
- Bus: {format_inr(usd_number_to_inr(plan.get('bus_option_min', 0)))} - {format_inr(usd_number_to_inr(plan.get('bus_option_max', 0)))}

HOTELS:
"""
        for hotel in plan['hotels']:
            summary_text += f"\n- {hotel['name']}: {format_inr(usd_number_to_inr(hotel['price_per_night']))}/night"
            summary_text += f"\n  Booking: {list(hotel['booking_links'].values())[0]}\n"
        
        summary_text += "\n\nACTIVITIES:\n"
        for activity in plan['activities']:
            summary_text += f"\n- {activity['name']}: {format_inr(usd_number_to_inr(activity['price']))}"
            summary_text += f"\n  Booking: {list(activity['booking_links'].values())[0]}\n"
        
        st.download_button(
            "📥 Download Plan (TXT)",
            summary_text,
            file_name=f"trip_plan_{plan['destination'].replace(' ', '_')}.txt",
            use_container_width=True
        )
    
    with col2:
        st.link_button(
            "🗺️ View on Google Maps",
            f"https://www.google.com/maps/search/{plan['destination']}",
            use_container_width=True
        )
    
    with col3:
        st.link_button(
            "📱 Share Trip",
            f"mailto:?subject=Trip to {plan['destination']}&body=Check out this travel plan!",
            use_container_width=True
        )

else:
    # Welcome screen
    st.markdown("""
    <div style='text-align: center; padding: 50px;'>
        <h1>Welcome to AI Travel Concierge! ✈️</h1>
        <p style='font-size: 20px;'>Plan your perfect trip with comprehensive booking options</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        ### 🏨 Hotels
        - Multiple options for every budget
        - Direct booking links
        - Verified reviews & ratings
        """)
    
    with col2:
        st.markdown("""
        ### ✈️ Flights
        - Compare prices across platforms
        - Skyscanner, Kayak, Google Flights
        - Best deals & routes
        """)
    
    with col3:
        st.markdown("""
        ### 🎯 Activities
        - Book experiences directly
        - Viator, GetYourGuide, TripAdvisor
        - Skip-the-line tickets
        """)
    
    st.info("👈 Fill in your trip details in the sidebar and click 'Generate Complete Travel Plan' to get started!")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 12px;'>
    🧳 AI Travel Concierge Agent | Complete Trip Planning with Real Booking Options
</div>
""", unsafe_allow_html=True)

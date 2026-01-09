import streamlit as st
import requests

st.set_page_config(page_title="AI Virtual Tour Guide", page_icon="🌍")

st.title("🌍 AI Virtual Tour Guide")
st.write("Search any location to find stays, car & bike rentals")

# -------- FREE OPENSTREETMAP API FUNCTION --------
def search_places(query):
    url = "https://nominatim.openstreetmap.org/search"
    params = {
        "q": query,
        "format": "json",
        "limit": 5
    }
    headers = {
        "User-Agent": "AI-Virtual-Tour-Guide"
    }
    response = requests.get(url, params=params, headers=headers)
    return response.json()

# -------- USER INPUT --------
location = st.text_input("📍 Enter Location (eg: Ooty, Chennai, Coimbatore)")

if st.button("Search"):
    if location.strip() == "":
        st.warning("Please enter a location")
    else:
        st.success(f"Results for {location}")

        # STAYS
        st.subheader("🏨 Stays / Hotels")
        hotels = search_places(f"hotels in {location}")
        if hotels:
            for h in hotels:
                st.write(h["display_name"])
                st.markdown(
                    f"[📍 View on Map](https://www.openstreetmap.org/{h['osm_type']}/{h['osm_id']})"
                )
        else:
            st.write("No hotels found")

        # CAR RENTALS
        st.subheader("🚗 Car Rentals")
        cars = search_places(f"car rental in {location}")
        if cars:
            for c in cars:
                st.write(c["display_name"])
                st.markdown(
                    f"[📍 View on Map](https://www.openstreetmap.org/{c['osm_type']}/{c['osm_id']})"
                )
        else:
            st.write("No car rentals found")

        # BIKE RENTALS
        st.subheader("🏍️ Bike Rentals")
        bikes = search_places(f"bike rental in {location}")
        if bikes:
            for b in bikes:
                st.write(b["display_name"])
                st.markdown(
                    f"[📍 View on Map](https://www.openstreetmap.org/{b['osm_type']}/{b['osm_id']})"
                )
        else:
            st.write("No bike rentals found")

        # AI ASSISTANT MESSAGE
        st.divider()
        st.info(
            f"I found stays and vehicle rentals in {location}. "
            "Click map links to view contact details and directions."
              )

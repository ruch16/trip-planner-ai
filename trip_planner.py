import streamlit as st

# Title
st.title("🌍 Personalized Trip Planner AI (Prototype)")

# Inputs
destination = st.text_input("Enter your destination:")
days = st.number_input("Number of days:", min_value=1, max_value=30, step=1)
interests = st.multiselect(
    "Select your interests:",
    ["History", "Adventure", "Food", "Shopping", "Nature", "Relaxation"]
)

# Button
if st.button("Generate Trip Plan"):
    if destination and days > 0 and interests:
        st.subheader(f"🗓 Trip Plan for {destination} ({days} days)")
        
        # Simple rule-based itinerary
        for i in range(1, days + 1):
            activity = interests[(i - 1) % len(interests)]
            st.write(f"Day {i}: Explore {activity} spots in {destination}")
        
        # Export option
        plan = "\n".join([f"Day {i}: Explore {interests[(i - 1) % len(interests)]} spots in {destination}" 
                          for i in range(1, days + 1)])
        st.download_button("⬇️ Download Trip Plan", plan, file_name="trip_plan.txt")
    else:
        st.warning("Please fill all details to generate a trip plan.")

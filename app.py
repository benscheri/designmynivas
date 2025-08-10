import streamlit as st

st.set_page_config(page_title="Design My Nivas", layout="wide")

st.title("🏠 Design My Nivas — Interior Design Estimator")

st.write("Welcome! Choose your home type, rooms, materials, and budget to get a tailored estimate.")

# Step 1: Home Type
home_type = st.selectbox("Select your home type", ["Apartment", "Independent House", "Villa", "Other"])

# Step 2: Number of Rooms
rooms = st.multiselect("Select rooms to design", ["Living Room", "Bedroom", "Kitchen", "Bathroom", "Dining Room", "Study Room"])

# Step 3: Material Quality
material_quality = st.radio("Choose material quality", ["Standard", "Premium", "Luxury"])

# Step 4: Upload Home Image/Floor Plan
uploaded_file = st.file_uploader("Upload your home image or floor plan (optional)", type=["jpg", "jpeg", "png", "pdf"])

# Step 5: Budget Range
budget = st.slider("Select your budget range (in ₹)", 100000, 5000000, (500000, 1500000), step=50000)

# Step 6: Location for Estimation
location = st.text_input("Enter your city or location")

# Calculate rough estimate
if st.button("Get Estimate"):
    base_rate = {
        "Standard": 1500,
        "Premium": 2500,
        "Luxury": 4000
    }
    total_area = len(rooms) * 150  # Approximate sq.ft per room
    estimated_cost = total_area * base_rate[material_quality]

    st.subheader("📊 Your Estimate")
    st.write(f"**Home Type:** {home_type}")
    st.write(f"**Rooms:** {', '.join(rooms) if rooms else 'Not selected'}")
    st.write(f"**Material Quality:** {material_quality}")
    st.write(f"**Estimated Area:** {total_area} sq.ft")
    st.write(f"**Estimated Cost:** ₹{estimated_cost:,.0f}")
    st.write(f"**Budget Range:** ₹{budget[0]:,} - ₹{budget[1]:,}")
    st.write(f"**Location:** {location if location else 'Not provided'}")

    if uploaded_file:
        st.image(uploaded_file, caption="Uploaded Home/Floor Plan", use_column_width=True)

    st.success("Your details have been recorded. Our team will contact you for a detailed consultation.")

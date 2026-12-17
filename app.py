"""BudgetBite AI - Streamlit website.

Run:  streamlit run app.py

Location:
- "Use my current location" asks the BROWSER for permission
  (navigator.geolocation through streamlit-js-eval). The browser/phone
  gives latitude + longitude. This needs HTTPS or localhost.
- If the user denies permission, they can select an area manually.
Restaurant prices come from data/menu.csv (SAMPLE prices, not live).
"""
import json
import math
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

BASE = Path(__file__).parent

st.set_page_config(page_title="BudgetBite AI", page_icon="🍔", layout="wide")
st.title("🍔 BudgetBite AI")
st.caption("Your Budget. Your Location. Your Best Meal.")
st.warning("Sample academic dataset: prices are illustrative, not live restaurant prices.")

AREAS = {
    "Johar Town": (31.4697, 74.2728),
    "Gulberg": (31.5105, 74.3441),
    "DHA Phase 5": (31.4690, 74.4090),
    "Model Town": (31.4820, 74.3260),
    "Wapda Town": (31.4320, 74.2590),
    "Iqbal Town": (31.5100, 74.2790),
    "Cantt": (31.5200, 74.3800),
    "Bahria Town": (31.3670, 74.1840),
}


def haversine_km(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


@st.cache_data
def load_data():
    return pd.read_csv(BASE / "data" / "menu.csv")


@st.cache_resource
def load_models():
    cat = joblib.load(BASE / "models" / "category_model.joblib")
    price = joblib.load(BASE / "models" / "price_model.joblib")
    return cat, price


df = load_data()
try:
    category_model, price_model = load_models()
except FileNotFoundError:
    st.error("Models not found. First run:  python train_model.py")
    st.stop()

# ---------------- Sidebar inputs ----------------
st.sidebar.header("Your meal plan")
budget = st.sidebar.number_input("Total budget (PKR)", 100, 20000, 1200, step=50)
persons = st.sidebar.number_input("For how many persons?", 1, 20, 4, step=1)
category = st.sidebar.selectbox(
    "Food preference", ["Any"] + sorted(df["category"].unique().tolist()))
radius = st.sidebar.slider("Search radius (km)", 1, 15, 5)
location_method = st.sidebar.radio(
    "Location", ["Use my current location", "Select area manually"])

user_lat = user_lon = None
if location_method == "Use my current location":
    try:
        from streamlit_js_eval import get_geolocation
        loc = get_geolocation()
        if loc and "coords" in loc:
            user_lat = loc["coords"]["latitude"]
            user_lon = loc["coords"]["longitude"]
            st.sidebar.success(f"Location received: {user_lat:.4f}, {user_lon:.4f}")
        elif loc and "error" in loc:
            st.sidebar.error("Location permission denied. Please select area manually.")
        else:
            st.sidebar.info("Click 'Get location' above and allow permission in your browser.")
    except ImportError:
        st.sidebar.error("Install streamlit-js-eval, or select area manually.")

if user_lat is None:
    area = st.sidebar.selectbox("Select your area", list(AREAS.keys()))
    user_lat, user_lon = AREAS[area]

budget_per_person = budget / persons
c1, c2, c3 = st.columns(3)
c1.metric("Total budget", f"Rs. {budget:,}")
c2.metric("Persons", persons)
c3.metric("Budget per person", f"Rs. {budget_per_person:,.0f}")

# ---------------- Recommendation logic ----------------
work = df.copy()
work["distance_km"] = work.apply(
    lambda r: haversine_km(user_lat, user_lon, r["latitude"], r["longitude"]), axis=1)
work = work[work["distance_km"] <= radius]
if category != "Any":
    work = work[work["category"] == category]

# How many units are needed so everyone can eat?
work["quantity_needed"] = work["serves_persons"].apply(
    lambda s: math.ceil(persons / s))
work["total_cost"] = work["quantity_needed"] * work["price_pkr"]
work["cost_per_person"] = work["total_cost"] / persons
work["remaining"] = budget - work["total_cost"]
work = work[work["total_cost"] <= budget].copy()

if work.empty:
    st.error("No meal found in this budget / radius. Increase budget or radius.")
else:
    # ML fair-price prediction -> value for money
    work["predicted_fair_price"] = price_model.predict(
        work[["category", "portion_size", "serves_persons", "restaurant_type"]])
    work["value_score"] = work["predicted_fair_price"] / work["price_pkr"]
    # Rank: good value, near, and uses budget well (not too cheap/small)
    work["rank_score"] = (
        work["value_score"] * 2
        - work["distance_km"] * 0.15
        + (work["total_cost"] / budget)
    )
    work = work.sort_values("rank_score", ascending=False)

    st.subheader(f"🏆 Best meals for {persons} person(s) under Rs. {budget:,}")
    show = work.head(12)[[
        "food_name", "restaurant", "area", "category", "price_pkr",
        "serves_persons", "quantity_needed", "total_cost",
        "cost_per_person", "remaining", "distance_km", "value_score",
    ]].rename(columns={
        "food_name": "Food", "restaurant": "Restaurant (sample)",
        "area": "Area", "category": "Category", "price_pkr": "Price (Rs.)",
        "serves_persons": "Serves", "quantity_needed": "Qty needed",
        "total_cost": "Total cost (Rs.)", "cost_per_person": "Per person (Rs.)",
        "remaining": "Remaining (Rs.)", "distance_km": "Distance (km)",
        "value_score": "Value score",
    })
    show["Distance (km)"] = show["Distance (km)"].round(2)
    show["Value score"] = show["Value score"].round(2)
    show["Per person (Rs.)"] = show["Per person (Rs.)"].round(0)
    st.dataframe(show, use_container_width=True, hide_index=True)

    best = work.iloc[0]
    st.success(
        f"⭐ AI pick: {best['food_name']} from {best['restaurant']} — "
        f"{int(best['quantity_needed'])} x Rs. {int(best['price_pkr'])} = "
        f"Rs. {int(best['total_cost'])} total, "
        f"Rs. {best['cost_per_person']:,.0f} per person, "
        f"Rs. {int(best['remaining'])} remaining, "
        f"{best['distance_km']:.1f} km away.")

    st.subheader("🗺️ Nearby restaurants on map")
    map_df = work.drop_duplicates("restaurant")[["latitude", "longitude"]]
    st.map(map_df)

# ---------------- Show the ML category model ----------------
st.subheader("🤖 Try the AI food-category model")
text = st.text_input("Write a food description",
                     "spicy chicken rice biryani with raita")
if st.button("Predict category"):
    pred = category_model.predict([text])[0]
    st.success(f"Predicted category: **{pred}**")

metrics_path = BASE / "results" / "metrics.json"
if metrics_path.exists():
    with st.expander("📊 Model test results (real, from training)"):
        st.json(json.loads(metrics_path.read_text(encoding="utf-8")))

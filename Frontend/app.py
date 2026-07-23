import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Page configuration
st.set_page_config(
    page_title="Dynamic Price Optimization System",
    page_icon="🏷️",
    layout="wide"
)

# Load saved model & product artifacts
@st.cache_resource
def load_artifacts():
    model = joblib.load('price_optimization_model.pkl')
    products = joblib.load('product_list.pkl')
    return model, products

try:
    model, products = load_artifacts()
except Exception as e:
    st.error("Error loading trained model. Please run the training pipeline code first to generate 'price_optimization_model.pkl'.")
    st.stop()

# Title Header
st.title("🏷️ Dynamic Price Optimization Dashboard")
st.markdown("Predict optimal product pricing based on competitor intelligence, inventory levels, total cost, and seasonality.")

st.divider()

# Sidebar Input Controls
st.sidebar.header("📊 Input Product Parameters")

selected_product = st.sidebar.selectbox("Select Product ID", sorted(products))

st.sidebar.subheader("Competitor Pricing ($)")
comp_1 = st.sidebar.number_input("Competitor 1 Price", min_value=1.0, value=89.9, step=1.0)
comp_2 = st.sidebar.number_input("Competitor 2 Price", min_value=1.0, value=95.0, step=1.0)
comp_3 = st.sidebar.number_input("Competitor 3 Price", min_value=1.0, value=85.0, step=1.0)

st.sidebar.subheader("Inventory & Cost Details")
qty = st.sidebar.number_input("Inventory Stock / Qty Sales", min_value=1, value=10, step=1)
freight_price = st.sidebar.number_input("Freight Price ($)", min_value=0.0, value=15.0, step=1.0)

# Calculate dynamic total cost estimate
est_unit_cost = (comp_1 + comp_2 + comp_3) / 3 * 0.60
default_total_cost = (est_unit_cost + freight_price) * qty

total_cost_price = st.sidebar.number_input("Total Cost Price ($)", min_value=1.0, value=float(default_total_cost), step=10.0)

st.sidebar.subheader("Seasonal & Rating Features")
month = st.sidebar.slider("Month of the Year", min_value=1, max_value=12, value=6)
product_score = st.sidebar.slider("Product Rating Score", min_value=1.0, max_value=5.0, value=4.2, step=0.1)

# Main Dashboard View
col1, col2 = st.columns([1, 1])

# Construct input dataframe for prediction
input_data = pd.DataFrame([{
    'product_id': selected_product,
    'comp_1': comp_1,
    'comp_2': comp_2,
    'comp_3': comp_3,
    'qty': qty,
    'total_cost_price': total_cost_price,
    'month': month,
    'freight_price': freight_price,
    'product_score': product_score
}])

# Predict optimal price
predicted_price = model.predict(input_data)[0]
unit_cost = (total_cost_price / qty) - freight_price
expected_margin_per_unit = predicted_price - max(unit_cost, 0) - freight_price
margin_pct = (expected_margin_per_unit / predicted_price) * 100 if predicted_price > 0 else 0

with col1:
    st.subheader("💡 Optimal Price Recommendation")
    st.metric(
        label="Recommended Unit Price",
        value=f"${predicted_price:.2f}",
        delta=f"{predicted_price - ((comp_1+comp_2+comp_3)/3):+.2f} vs Avg Comp"
    )
    
    st.subheader("📈 Financial Breakdown")
    m1, m2 = st.columns(2)
    m1.metric("Est. Profit / Unit", f"${expected_margin_per_unit:.2f}")
    m2.metric("Profit Margin %", f"{margin_pct:.1f}%")

with col2:
    st.subheader("⚔️ Competitor Price Benchmarking")
    comp_df = pd.DataFrame({
        "Market Player": ["Competitor 1", "Competitor 2", "Competitor 3", "Predicted Price"],
        "Price ($)": [comp_1, comp_2, comp_3, predicted_price]
    })
    st.bar_chart(comp_df.set_index("Market Player"))

st.divider()

# Input Details Table
st.subheader("📋 Feature Summary")
st.dataframe(input_data, use_container_width=True)
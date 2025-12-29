import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt

# Load model files
model = joblib.load("rf_load_model.pkl")
scaler = joblib.load("scaler.pkl")
encoder = joblib.load("circle_encoder.pkl")

# Load dataset for visualization
df = pd.read_csv("C:\\Users\\Likhith\\OneDrive\\Desktop\\final AEC.csv")

# App UI
st.set_page_config(page_title="Agricultural Load Prediction", layout="centered")
st.title("🌾 Agricultural Load Prediction & Seasonal Analysis")
st.caption("TGSPDCL | Random Forest Model")

st.divider()

# Input section
circle = st.selectbox("Select Circle", sorted(df['circle'].unique()))
units = st.number_input("Enter Electricity Units (kWh)", min_value=0.0)

if st.button("Predict Load & Visualize"):

    # Encode input
    circle_enc = encoder.transform([circle])[0]

    # Assume Zaid season (worst-case planning)
    input_data = np.array([[circle_enc, units, 2]])
    input_scaled = scaler.transform(input_data)

    # Prediction
    predicted_load = model.predict(input_scaled)[0]

    st.success(f"🔌 Predicted Required Load: **{predicted_load:.2f} kW**")

    # -------- SEASON-WISE ANALYSIS --------
    st.subheader("📊 Season-wise Load & Units Fluctuation")

    season_map = {0: 'Rabi', 1: 'Kharif', 2: 'Zaid'}

    season_df = (
        df[df['circle'] == circle]
        .groupby('season')[['units', 'load']]
        .mean()
        .reset_index()
    )

    season_df['season'] = season_df['season'].map(season_map)

    # Plot
    fig, ax = plt.subplots()
    ax.plot(season_df['season'], season_df['load'], marker='o', label='Load (kW)')
    ax.plot(season_df['season'], season_df['units'], marker='s', label='Units (kWh)')
    ax.set_xlabel("Season")
    ax.set_ylabel("Average Value")
    ax.set_title(f"Season-wise Load & Units for {circle}")
    ax.legend()

    st.pyplot(fig)

    # Interpretation
    st.info("""
    🔍 **Insights**
    • Zaid season shows the highest load requirement  
    • Seasonal fluctuation affects infrastructure demand  
    • Area-wise factors dominate over seasonal effects  
    • Useful for transformer capacity planning
    """)

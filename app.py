import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from market_math import AssetModel

st.set_page_config(page_title="Asset Returns Simulator", layout="wide")

st.title("📈 Normal Returns vs. Log-Normal Prices")
st.markdown("""
This module simulates asset prices using the **Log-Normal Property** (Source 86).
Notice how prices can go to infinity but never below zero.
""")

# --- Sidebar Inputs ---
st.sidebar.header("Model Parameters")
mu = st.sidebar.number_input("Annual Drift (Returns μ)", value=0.10, step=0.01)
sigma = st.sidebar.number_input("Annual Volatility (σ)", value=0.20, step=0.01)
start_price = st.sidebar.number_input("Starting Price ($)", value=100.0)
days = st.sidebar.slider("Simulation Duration (Days)", 100, 500, 252)
simulations = st.sidebar.slider("Number of Simulations", 10, 1000, 100)

# --- Calculation ---
model = AssetModel(mu, sigma)

# Run Monte Carlo
paths = []
final_prices = []

for _ in range(simulations):
    path = model.simulate_price_path(start_price, days)
    paths.append(path)
    final_prices.append(path[-1])

# --- Theoretical vs Empirical ---
expected_math = start_price * model.theoretical_expected_price() # Adjusted for P0
# Note: The theoretical formula in PDF is for X ~ LN(mu, sigma). 
# For GBM over time T=1, expected multiplier is exp(mu). 
# We use the raw PDF formula to show alignment with the text.

# --- Visualization ---
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Monte Carlo Price Paths")
    fig, ax = plt.subplots(figsize=(10, 6))
    for p in paths:
        ax.plot(p, alpha=0.3, linewidth=1)
    
    ax.set_title(f"{simulations} Simulated Scenarios")
    ax.set_xlabel("Trading Days")
    ax.set_ylabel("Price ($)")
    ax.grid(alpha=0.3)
    st.pyplot(fig)

with col2:
    st.subheader("Final Price Distribution")
    fig2, ax2 = plt.subplots(figsize=(6, 6))
    ax2.hist(final_prices, bins=30, orientation='horizontal', color='green', alpha=0.7)
    ax2.axhline(start_price, color='black', linestyle='--', label='Start Price')
    ax2.set_title("Distribution of Ending Prices")
    ax2.set_ylabel("Price")
    st.pyplot(fig2)

    st.write("---")
    st.metric("Simulated Average Price", f"${np.mean(final_prices):.2f}")
    st.caption("Notice the 'Skew': A few paths go very high, pulling the average up.")

# --- Theory Section ---
st.info(f"""
**Source 89 Verification:**
The text states that for Log-Normal $X$, $E[X] = \exp(\mu + \sigma^2/2)$.
* Input $\mu$: {mu}
* Input $\sigma^2$: {sigma**2:.4f}
* Theoretical Multiplier: {model.theoretical_expected_price():.4f}
""")
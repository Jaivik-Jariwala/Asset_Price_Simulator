
# Log-Normal Price Simulator: GBM & Asset Pricing 📈

## Overview

The **Log-Normal Price Simulator** is a fundamental quantitative tool that models the evolution of asset prices over time. It demonstrates a core concept in financial engineering: while **Returns** are often modeled as Normally Distributed (Bell Curve), **Prices** must be modeled as Log-Normally Distributed.

This distinction is critical because asset prices cannot be negative (limited liability), and returns compound multiplicatively, not additively. This tool uses **Geometric Brownian Motion (GBM)** to generate thousands of potential future price paths, comparing the simulated outcomes against theoretical expectations.

---

## 1. Theoretical Background

### The Core Problem

Why can't we just use a standard Normal Distribution to model stock prices?

1. **Limited Liability:** A Normal distribution extends from **$-\infty$** to **$+\infty$**. A stock price cannot go below $0.
2. **Compounding:** If a stock goes up 50% and then down 50%, you don't break even (you lose 25%). Standard addition doesn't capture this; multiplicative logic is required.

### The Statistical Model: Geometric Brownian Motion (GBM)

We model the stock price **$S_t$** using a stochastic differential equation (SDE):

$$
dS_t = \mu S_t dt + \sigma S_t dW_t
$$

The solution to this equation gives us the specific formula used in the code to step from day **$t-1$** to day **$t$**:

$$
S_t = S_{t-1} \cdot e^{(\mu - \frac{1}{2}\sigma^2)\Delta t + \sigma \sqrt{\Delta t} Z}
$$

Where:

* **$\mu$ (Mu):** The expected annual drift (return).
* **$\sigma$ (Sigma):** The annual volatility.
* **$Z$:** A random draw from a Standard Normal Distribution (**$\sim N(0, 1)$**).
* **$-\frac{1}{2}\sigma^2$:** This is the "Volatility Drag" or Ito correction. High volatility mathematically drags down the long-term compounded growth rate.

### Log-Normal Distribution

Because the *logarithm* of the price follows a Normal distribution, the price itself follows a **Log-Normal** distribution.

* **PDF:**
* **Skew:** Unlike the symmetrical Bell Curve, the Log-Normal curve is skewed to the right. This represents the reality that a stock can only drop 100% (to zero), but can gain 1000% or more (infinite upside).

---

## 2. Real-World Quant Firm Applications

This logic is the bedrock of **Derivatives Pricing** and  **Long-Term Risk Modeling** .

### Application A: Option Pricing (Black-Scholes)

* **Context:** Equity Derivatives Desk (e.g., Morgan Stanley, Goldman Sachs).
* **The Problem:** How much should a "Call Option" (the right to buy Apple at $200) cost?
* **The Implementation:**
  * The famous **Black-Scholes Model** assumes exactly what this code simulates: that prices follow Geometric Brownian Motion.
  * Quants use the closed-form properties of the Log-Normal distribution (calculated in `market_math.py`) to price billions of dollars in options instantly.
  * *Correction:* If the market implies a "Fat Tail" (prices jump more than GBM predicts), they adjust the **$\sigma$** parameter (Implied Volatility Surface).

### Application B: Potential Future Exposure (PFE)

* **Context:** Credit Risk Management (Counterparty Risk).
* **The Problem:** A bank enters a 5-year swap with a client. If the client goes bankrupt in Year 3, how much does the client owe the bank?
* **The Implementation:**
  * The bank cannot know the exact price of the asset in Year 3.
  * They run a **Monte Carlo Simulation** (using GBM logic) to generate 10,000 paths for the asset.
  * They look at the **99th percentile** of the simulated prices (the "Peak Exposure").
  * **Action:** The bank sets a credit limit or demands collateral based on this simulated peak, preventing a default from destroying the bank.

---

## 3. Project Structure

The project consists of two main files:

1. **`market_math.py` (The Quant Library)** : A Python class that implements the statistical formulas for Log-Normal expectations and the GBM path generator.
2. **`app.py` (The Dashboard)** : A Streamlit user interface that visualizes the "Spaghetti Plot" of random paths and the final histogram of prices.

---

## 4. Code Deep Dive

### The Logic: `market_math.py`

This file contains the `AssetModel` class.

* **`theoretical_expected_price(self)`** :
* Calculates the mean of the Log-Normal distribution: **$E[X] = e^{\mu + \frac{\sigma^2}{2}}$**.
* *Note:* This helps validate if the Monte Carlo average converges to the mathematical truth.
* **`simulate_price_path(self, start_price, days)`** :
* This implements the GBM discretized loop.
* **Step 1:** Generate `Z`, a vector of random numbers (standard normal).
* **Step 2:** Calculate the `drift` term: **$(\mu - 0.5\sigma^2) \times dt$**.
* **Step 3:** Calculate the `diffusion` (shock) term: **$\sigma \sqrt{dt} \times Z$**.
* **Step 4:** `np.exp(drift + diffusion)` gives the daily multiplier.
* **Step 5:** `np.cumprod` (Cumulative Product) chains these multipliers to create the full price path starting from **$P_0$**.

### The Visualization: `app.py`

* **Inputs:** Users define **$\mu$**, **$\sigma$**, and simulation duration.
* **Plot 1 (The Spaghetti Plot):** Visualizes the randomness. You will see paths diverging over time—the "Cone of Uncertainty." The width of this cone is determined by **$\sigma$**.
* **Plot 2 (The Histogram):** Shows the distribution of final prices.
  * You will observe it is **not** a Bell Curve. It typically has a long tail to the right (some lucky paths go "to the moon") and is bunched up on the left (many paths lose value).

---

## 5. Installation & Usage

### Prerequisites

* Python 3.8+
* Libraries: `numpy`, `matplotlib`, `streamlit`.

### Installation

**Bash**

```
pip install -r requirements.txt
```

### Running the App

Launch the interactive dashboard:

**Bash**

```
streamlit run app.py
```

---

## 6. Example Scenario

Scenario: Understanding Volatility Drag.

A stock has a high return ($\mu = 10\%$) but extreme volatility ($\sigma = 50\%$). Is it a good investment?

**Configuration:**

* **Drift (**$\mu$**):** 0.10
* **Volatility (**$\sigma$**):** 0.50
* **Start Price:** $100

**Output Interpretation:**

1. **Theoretical Mean:** The average price might be high (driven by a few lucky paths hitting $500+).
2. **Median Outcome:** Most paths will actually generally trend **downwards** or stay flat.
3. **The Math:** The growth rate is **$\mu - 0.5\sigma^2$**.
   * Calculation: **$0.10 - 0.5(0.50^2) = 0.10 - 0.125 = -0.025$**.
   * **Verdict:** The "Geometric Drift" is  **-2.5%** . Even though the arithmetic average return is positive, the volatility is so high that the *most likely* outcome for a long-term investor is losing money. This tool visually proves why minimizing volatility is crucial for long-term compounding.

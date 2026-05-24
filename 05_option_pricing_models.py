# Project 5: Option Pricing Models Comparison
# Name: Rahul Solanki
# Description:
# This project prices a European call option using three methods:
# 1. Binomial Tree
# 2. Black-Scholes
# 3. Monte Carlo Simulation
# It then compares the model outputs using a table and bar chart.

import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import norm


# --------------------------------------------------
# Step 1: Define option inputs
# --------------------------------------------------

S0 = 100          # Current stock price
K = 105           # Strike price
T = 1             # Time to maturity in years
r = 0.05          # Risk-free rate
sigma = 0.20      # Volatility

N = 100           # Number of steps for Binomial Tree
num_sims = 10000  # Number of simulations for Monte Carlo


# --------------------------------------------------
# Step 2: Binomial Tree Model
# --------------------------------------------------

def european_call_binomial(S0, K, T, r, sigma, N):
    dt = T / N

    u = math.exp(sigma * math.sqrt(dt))
    d = 1 / u

    R = math.exp(r * dt)

    p = (R - d) / (u - d)

    discount_factor = math.exp(-r * dt)

    option_values = []

    for i in range(N + 1):
        stock_price = S0 * (u ** i) * (d ** (N - i))
        payoff = max(stock_price - K, 0)
        option_values.append(payoff)

    option_values = np.array(option_values)

    for step in range(N - 1, -1, -1):
        new_option_values = []

        for i in range(step + 1):
            option_value = discount_factor * (
                p * option_values[i + 1] + (1 - p) * option_values[i]
            )

            new_option_values.append(option_value)

        option_values = np.array(new_option_values)

    return option_values[0]


# --------------------------------------------------
# Step 3: Black-Scholes Model
# --------------------------------------------------

def black_scholes_call(S0, K, T, r, sigma):
    d1 = (
        math.log(S0 / K) + (r + 0.5 * sigma ** 2) * T
    ) / (sigma * math.sqrt(T))

    d2 = d1 - sigma * math.sqrt(T)

    call_price = (
        S0 * norm.cdf(d1)
        - K * math.exp(-r * T) * norm.cdf(d2)
    )

    return call_price


# --------------------------------------------------
# Step 4: Monte Carlo Simulation Model
# --------------------------------------------------

def monte_carlo_call(S0, K, T, r, sigma, num_sims):
    np.random.seed(42)

    Z = np.random.standard_normal(num_sims)

    ST = S0 * np.exp(
        (r - 0.5 * sigma ** 2) * T
        + sigma * math.sqrt(T) * Z
    )

    payoffs = np.maximum(ST - K, 0)

    call_price = math.exp(-r * T) * np.mean(payoffs)

    return call_price


# --------------------------------------------------
# Step 5: Run all three models
# --------------------------------------------------

binomial_price = european_call_binomial(S0, K, T, r, sigma, N)

black_scholes_price = black_scholes_call(S0, K, T, r, sigma)

monte_carlo_price = monte_carlo_call(S0, K, T, r, sigma, num_sims)


print("European Call Price using Binomial Tree:", round(binomial_price, 4))
print("European Call Price using Black-Scholes:", round(black_scholes_price, 4))
print("European Call Price using Monte Carlo:", round(monte_carlo_price, 4))


# --------------------------------------------------
# Step 6: Create comparison table
# --------------------------------------------------

comparison_table = pd.DataFrame({
    "Model": [
        "Binomial Tree",
        "Black-Scholes",
        "Monte Carlo Simulation"
    ],
    "European Call Price": [
        binomial_price,
        black_scholes_price,
        monte_carlo_price
    ]
})

comparison_table["European Call Price"] = comparison_table["European Call Price"].round(4)

print("\nOption Pricing Model Comparison:")
print(comparison_table)


# --------------------------------------------------
# Step 7: Plot comparison chart
# --------------------------------------------------

plt.figure(figsize=(10, 6))

plt.bar(
    comparison_table["Model"],
    comparison_table["European Call Price"]
)

plt.title("Comparison of European Call Option Pricing Models")
plt.xlabel("Pricing Model")
plt.ylabel("European Call Price")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("charts/option_pricing_model_comparison_chart.png", dpi=300)
plt.show()
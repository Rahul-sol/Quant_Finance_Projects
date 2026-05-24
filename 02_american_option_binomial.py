# Project 2: American Call Option Pricing using Binomial Tree
# Name: Rahul Solanki
# Description:
# This project prices an American call option using the binomial tree method.
# The model calculates terminal payoffs, works backward through the tree,
# checks early exercise at every node, and shows convergence across step sizes.

import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# --------------------------------------------------
# Step 1: Define American call option pricing function
# --------------------------------------------------

def american_call_binomial(S0, K, T, r, sigma, N):
    # Time per step
    dt = T / N

    # Up and down factors
    u = math.exp(sigma * math.sqrt(dt))
    d = 1 / u

    # Risk-free growth factor and discount factor
    R = math.exp(r * dt)
    discount_factor = math.exp(-r * dt)

    # Risk-neutral probability
    p = (R - d) / (u - d)

    # Calculate option payoffs at maturity
    option_values = []

    for i in range(N + 1):
        stock_price = S0 * (u ** i) * (d ** (N - i))
        payoff = max(stock_price - K, 0)
        option_values.append(payoff)

    option_values = np.array(option_values)

    # Work backward through the tree
    for step in range(N - 1, -1, -1):
        new_option_values = []

        for i in range(step + 1):
            stock_price = S0 * (u ** i) * (d ** (step - i))

            hold_value = discount_factor * (
                p * option_values[i + 1] + (1 - p) * option_values[i]
            )

            exercise_value = max(stock_price - K, 0)

            american_value = max(hold_value, exercise_value)

            new_option_values.append(american_value)

        option_values = np.array(new_option_values)

    return option_values[0]


# --------------------------------------------------
# Step 2: Inputs
# --------------------------------------------------

S0 = 90          # Current stock price
K = 90           # Strike price
T = 3            # Time to maturity in years
r = 0.05         # Risk-free rate
sigma = 0.25     # Volatility

steps_list = [2, 20, 100, 1000, 2000]


# --------------------------------------------------
# Step 3: Calculate option price for different steps
# --------------------------------------------------

results = []

for N in steps_list:
    price = american_call_binomial(S0, K, T, r, sigma, N)

    results.append({
        "Steps": N,
        "American Call Price": price
    })


# --------------------------------------------------
# Step 4: Create results table
# --------------------------------------------------

results_df = pd.DataFrame(results)

results_df["American Call Price"] = results_df["American Call Price"].round(6)

print("American Call Option Prices using Binomial Tree:")
print(results_df)


# --------------------------------------------------
# Step 5: Plot convergence chart
# --------------------------------------------------

plt.figure(figsize=(10, 6))

plt.plot(
    results_df["Steps"],
    results_df["American Call Price"],
    marker="o",
    label="American Call Price"
)

plt.title("Convergence of American Call Price using Binomial Tree")
plt.xlabel("Number of Steps")
plt.ylabel("American Call Option Price")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("charts/american_option_convergence_chart.png", dpi=300)
plt.show()
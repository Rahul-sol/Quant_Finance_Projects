# Project 3: VaR and Expected Shortfall Risk Management Model
# Name: Rahul Solanki
# Description:
# This project calculates market risk using Historical VaR,
# Historical Expected Shortfall, Parametric VaR, Monte Carlo VaR,
# and Monte Carlo Expected Shortfall on RIL closing price data.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm


# --------------------------------------------------
# Step 1: Read price data
# --------------------------------------------------

file_path = "data/RIL_Closing.csv"

df = pd.read_csv(file_path)


# --------------------------------------------------
# Step 2: Prepare the data
# --------------------------------------------------

df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

df = df.sort_values('Date')


# --------------------------------------------------
# Step 3: Calculate daily returns
# --------------------------------------------------

df['Return'] = df['Close'].pct_change()

returns = df['Return'].dropna()


# --------------------------------------------------
# Step 4: Define inputs
# --------------------------------------------------

portfolio_value = 200000
confidence_level = 0.95


# --------------------------------------------------
# Step 5: Historical VaR
# --------------------------------------------------

var_percentile = 1 - confidence_level

historical_var_return = np.percentile(
    returns,
    var_percentile * 100
)

historical_var = portfolio_value * abs(historical_var_return)


# --------------------------------------------------
# Step 6: Historical Expected Shortfall
# --------------------------------------------------

historical_tail_losses = returns[returns <= historical_var_return]

historical_es_return = historical_tail_losses.mean()

historical_expected_shortfall = portfolio_value * abs(historical_es_return)


# --------------------------------------------------
# Step 7: Parametric VaR
# --------------------------------------------------

mean_return = returns.mean()

volatility = returns.std()

z_score = norm.ppf(1 - confidence_level)

parametric_var_return = mean_return + z_score * volatility

parametric_var = portfolio_value * abs(parametric_var_return)


# --------------------------------------------------
# Step 8: Monte Carlo VaR
# --------------------------------------------------

np.random.seed(42)

num_simulations = 10000

simulated_returns = np.random.normal(
    mean_return,
    volatility,
    num_simulations
)

monte_carlo_var_return = np.percentile(
    simulated_returns,
    var_percentile * 100
)

monte_carlo_var = portfolio_value * abs(monte_carlo_var_return)


# --------------------------------------------------
# Step 9: Monte Carlo Expected Shortfall
# --------------------------------------------------

monte_carlo_tail_losses = simulated_returns[
    simulated_returns <= monte_carlo_var_return
]

monte_carlo_es_return = monte_carlo_tail_losses.mean()

monte_carlo_expected_shortfall = portfolio_value * abs(monte_carlo_es_return)


# --------------------------------------------------
# Step 10: Create comparison table
# --------------------------------------------------

comparison_table = pd.DataFrame({
    "Risk Measure": [
        "Historical VaR",
        "Historical Expected Shortfall",
        "Parametric VaR",
        "Monte Carlo VaR",
        "Monte Carlo Expected Shortfall"
    ],
    "Return Level": [
        historical_var_return,
        historical_es_return,
        parametric_var_return,
        monte_carlo_var_return,
        monte_carlo_es_return
    ],
    "Amount": [
        historical_var,
        historical_expected_shortfall,
        parametric_var,
        monte_carlo_var,
        monte_carlo_expected_shortfall
    ]
})

comparison_table["Return Level"] = comparison_table["Return Level"].round(6)
comparison_table["Amount"] = comparison_table["Amount"].round(2)

print("VaR and Expected Shortfall Comparison:")
print(comparison_table)


# --------------------------------------------------
# Step 11: Plot comparison chart
# --------------------------------------------------

plt.figure(figsize=(12, 6))

plt.bar(
    comparison_table["Risk Measure"],
    comparison_table["Amount"]
)

plt.title("Comparison of VaR and Expected Shortfall Methods")
plt.xlabel("Risk Measure")
plt.ylabel("Amount")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("charts/var_risk_comparison_chart.png", dpi=300)
plt.show()
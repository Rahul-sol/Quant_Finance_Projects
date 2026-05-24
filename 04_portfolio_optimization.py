# Project 4: Portfolio Optimization
# Name: Rahul Solanki
# Description:
# This project calculates portfolio return, portfolio risk, and Sharpe Ratio.
# It then simulates 10,000 random portfolios and identifies the portfolio
# with the maximum Sharpe Ratio.

import numpy as np
import matplotlib.pyplot as plt


# --------------------------------------------------
# Step 1: Define asset returns and covariance matrix
# --------------------------------------------------

asset_returns = np.array([0.10, 0.15, 0.20])

cov_matrix = np.array([
    [0.040, 0.010, 0.005],
    [0.010, 0.090, 0.015],
    [0.005, 0.015, 0.160]
])

risk_free_rate = 0.05


# --------------------------------------------------
# Step 2: Fixed portfolio weights
# --------------------------------------------------

fixed_weights = np.array([0.40, 0.35, 0.25])


# --------------------------------------------------
# Step 3: Calculate fixed portfolio return
# --------------------------------------------------

fixed_portfolio_return = np.sum(asset_returns * fixed_weights)


# --------------------------------------------------
# Step 4: Calculate fixed portfolio risk
# --------------------------------------------------

fixed_portfolio_variance = np.dot(
    fixed_weights.T,
    np.dot(cov_matrix, fixed_weights)
)

fixed_portfolio_risk = np.sqrt(fixed_portfolio_variance)


# --------------------------------------------------
# Step 5: Calculate fixed portfolio Sharpe Ratio
# --------------------------------------------------

fixed_sharpe_ratio = (
    fixed_portfolio_return - risk_free_rate
) / fixed_portfolio_risk


print("Fixed Portfolio")
print("Return:", round(fixed_portfolio_return, 4))
print("Return (%):", round(fixed_portfolio_return * 100, 2))
print("Risk:", round(fixed_portfolio_risk, 4))
print("Risk (%):", round(fixed_portfolio_risk * 100, 2))
print("Sharpe Ratio:", round(fixed_sharpe_ratio, 4))


# --------------------------------------------------
# Step 6: Simulate random portfolios
# --------------------------------------------------

np.random.seed(42)

num_portfolios = 10000

portfolio_returns = []
portfolio_risks = []
portfolio_sharpes = []
portfolio_weights = []

for i in range(num_portfolios):
    random_weights = np.random.random(3)
    random_weights = random_weights / np.sum(random_weights)

    portfolio_return = np.sum(asset_returns * random_weights)

    portfolio_variance = np.dot(
        random_weights.T,
        np.dot(cov_matrix, random_weights)
    )

    portfolio_risk = np.sqrt(portfolio_variance)

    sharpe_ratio = (
        portfolio_return - risk_free_rate
    ) / portfolio_risk

    portfolio_returns.append(portfolio_return)
    portfolio_risks.append(portfolio_risk)
    portfolio_sharpes.append(sharpe_ratio)
    portfolio_weights.append(random_weights)


# --------------------------------------------------
# Step 7: Convert lists to NumPy arrays
# --------------------------------------------------

portfolio_returns = np.array(portfolio_returns)
portfolio_risks = np.array(portfolio_risks)
portfolio_sharpes = np.array(portfolio_sharpes)
portfolio_weights = np.array(portfolio_weights)


# --------------------------------------------------
# Step 8: Identify maximum Sharpe Ratio portfolio
# --------------------------------------------------

max_sharpe_index = np.argmax(portfolio_sharpes)

max_sharpe_return = portfolio_returns[max_sharpe_index]
max_sharpe_risk = portfolio_risks[max_sharpe_index]
max_sharpe_ratio = portfolio_sharpes[max_sharpe_index]
max_sharpe_weights = portfolio_weights[max_sharpe_index]


print("\nMaximum Sharpe Ratio Portfolio")
print("Return:", round(max_sharpe_return, 4))
print("Return (%):", round(max_sharpe_return * 100, 2))
print("Risk:", round(max_sharpe_risk, 4))
print("Risk (%):", round(max_sharpe_risk * 100, 2))
print("Sharpe Ratio:", round(max_sharpe_ratio, 4))

print("\nMaximum Sharpe Portfolio Weights")
print("Asset A:", round(max_sharpe_weights[0] * 100, 2), "%")
print("Asset B:", round(max_sharpe_weights[1] * 100, 2), "%")
print("Asset C:", round(max_sharpe_weights[2] * 100, 2), "%")


# --------------------------------------------------
# Step 9: Plot risk-return scatter chart
# --------------------------------------------------

plt.figure(figsize=(12, 7))

plt.scatter(
    portfolio_risks,
    portfolio_returns,
    c=portfolio_sharpes,
    cmap="viridis"
)

plt.colorbar(label="Sharpe Ratio")

plt.scatter(
    max_sharpe_risk,
    max_sharpe_return,
    marker="*",
    s=300,
    label="Maximum Sharpe Portfolio"
)

plt.title("Portfolio Optimization: Risk vs Return")
plt.xlabel("Portfolio Risk")
plt.ylabel("Portfolio Return")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("charts/portfolio_optimization_chart.png", dpi=300)
plt.show()
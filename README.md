# Quant Finance Projects using Python

This repository contains a collection of beginner-to-intermediate quantitative finance projects built using Python.

The projects cover trading strategy analysis, option pricing, risk management, and portfolio optimization. The main objective is to apply finance concepts through Python-based modelling, data analysis, and visualization.

## Projects Included

### 1. SMA Crossover Trading Strategy

This project implements a Simple Moving Average crossover strategy using RIL closing price data.

The model calculates:

- 20-day Simple Moving Average
- 50-day Simple Moving Average
- Buy signals when the 20-day SMA crosses above the 50-day SMA
- Sell signals when the 20-day SMA crosses below the 50-day SMA

Output:

- Buy/sell signal table
- SMA crossover chart

File:

```text
01_SMA_Crossover_Strategy.py 
```

---

### 2. American Call Option Pricing using Binomial Tree

This project prices an American call option using the binomial tree method.

The model calculates:

- Up and down factors using volatility
- Risk-neutral probability
- Terminal option payoff
- Backward induction
- Early exercise value
- Option price convergence across different step sizes

Output:

- American call option prices for different step counts
- Convergence chart

File:

```text
02_american_option_binomial.py
```

---

### 3. VaR and Expected Shortfall Risk Management Model

This project calculates market risk using RIL daily returns.

The model calculates:

- Historical VaR
- Historical Expected Shortfall
- Parametric VaR
- Monte Carlo VaR
- Monte Carlo Expected Shortfall

Output:

- Risk comparison table
- VaR and Expected Shortfall comparison chart

File:

```text
03_var_risk_management.py
```

---

### 4. Portfolio Optimization

This project builds a portfolio optimization model using three assets.

The model calculates:

- Portfolio return
- Portfolio risk using covariance matrix
- Sharpe Ratio
- 10,000 randomly generated portfolios
- Maximum Sharpe Ratio portfolio

Output:

- Fixed portfolio return, risk, and Sharpe Ratio
- Maximum Sharpe Ratio portfolio weights
- Risk-return scatter plot

File:

```text
04_portfolio_optimization.py
```

---

### 5. European Option Pricing Models Comparison

This project prices a European call option using three different methods.

The models used are:

- Binomial Tree
- Black-Scholes
- Monte Carlo Simulation

Output:

- Option pricing comparison table
- Model comparison bar chart

File:

```text
05_option_pricing_models.py
```

---

## Tools and Libraries Used

```text
Python
pandas
NumPy
Matplotlib
SciPy
```

## Repository Structure

```text
Quant_Finance_Projects
│
├── data
│   └── RIL_Closing.csv
│
├── charts
│   ├── sma_crossover_strategy_chart.png
│   ├── american_option_convergence_chart.png
│   ├── var_risk_comparison_chart.png
│   ├── portfolio_optimization_chart.png
│   └── option_pricing_model_comparison_chart.png
│
├── 01_SMA_Crossover_Strategy.py
├── 02_american_option_binomial.py
├── 03_var_risk_management.py
├── 04_portfolio_optimization.py
├── 05_option_pricing_models.py
└── README.md
```

## Key Finance Concepts Covered

```text
Simple Moving Average
Trading signals
American options
European options
Binomial tree pricing
Black-Scholes model
Monte Carlo simulation
Value at Risk
Expected Shortfall
Portfolio risk
Covariance matrix
Sharpe Ratio
Risk-return tradeoff
```

## Key Python Concepts Covered

```text
Reading CSV files
DataFrames
Rolling averages
NumPy arrays
Functions
For loops
Conditional logic
Random simulations
Matrix multiplication
Data visualization
Comparison tables
```

## Project Objective

The objective of this repository is to demonstrate practical application of quantitative finance concepts using Python.

These projects were created as part of a learning journey toward roles in financial engineering, quantitative analysis, risk analytics, portfolio analytics, and model validation.

## Author

Rahul Solanki

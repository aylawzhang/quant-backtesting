import pandas as pd
import matplotlib.pyplot as plt
import math

from data import clean_data, daily_returns

# ==========================================
# 1. EXTRACT CLOSING PRICES
# ==========================================

# Extract SPY adjusted closing prices
closing_prices = clean_data['Close']

# ==========================================
# 2. CALCULATE MOVING AVERAGES
# ==========================================

# Calculate 20-day moving average
sma20 = closing_prices.rolling(window=20).mean()
print("First valid 20-day MA:")
print(sma20.dropna().head(n=5))

# Calculate 50-day moving average
sma50 = closing_prices.rolling(window=50).mean()
print("\nFirst valid 50-day MA:")
print(sma50.dropna().head(n=5))
print('\n')

# ==========================================
# 3. GENERATE TRADING SIGNALS
# ==========================================

# 1 = invested in SPY
# 0 = holding cash
signal = (sma20 > sma50).astype(int)

# ==========================================
# 4. VISUALIZE THE STRATEGY
# ==========================================

plt.figure(figsize=(14, 7))

plt.plot(closing_prices.index, closing_prices, label="SPY Closing Price")
plt.plot(sma20.index, sma20, label="20-Day MA")
plt.plot(sma50.index, sma50, label="50-Day MA")

plt.title("SPY Moving Average Crossover")
plt.xlabel("Date")
plt.ylabel("Adjusted Closing Price ($)")
plt.legend()
plt.grid(True)
plt.tight_layout()
# plt.show()

# Inspect trading signals
print(signal.value_counts())

# ==========================================
# 5. CALCULATE STRATEGY RETURNS
# ==========================================

# Shift signal forward by one trading day
position = signal.shift(1)

# Calculate daily strategy returns
strategy_returns = position * daily_returns

# Inspect results
# print(position.head(60))
# print(strategy_returns.head(60))
print(strategy_returns.describe(), '\n')

# ==========================================
# 6. CALCULATE CUMULATIVE RETURNS
# ==========================================

# # Calculate cumulative growth of the strategy
# strategy_cumulative = (1 + strategy_returns).cumprod()

# # Calculate cumulative growth of buy-and-hold SPY
# benchmark_cumulative = (1 + daily_returns).cumprod()

INITIAL = 10000

# strategy_value = strategy_cumulative * INITIAL
# benchmark_value = benchmark_cumulative * INITIAL

# ==========================================
# 7. ALIGN THE EVALUATION PERIOD
# ==========================================

# Find the first date when the 50-day MA is valid
first_valid_date = sma50.first_valid_index()

# Find its integer position
first_valid_position = closing_prices.index.get_loc(first_valid_date)

# Get the next trading date
evaluation_start = closing_prices.index[first_valid_position + 1]

# Restrict both return series to the same period
strategy_returns_eval = strategy_returns.loc[evaluation_start:]
benchmark_returns_eval = daily_returns.loc[evaluation_start:]

# Recalculate cumulative portfolio values
strategy_cumulative_eval = (1 + strategy_returns_eval).cumprod()
benchmark_cumulative_eval = (1 + benchmark_returns_eval).cumprod()

strategy_value_eval = strategy_cumulative_eval * INITIAL
benchmark_value_eval = benchmark_cumulative_eval * INITIAL

print("Evaluation start:", evaluation_start)
print("Strategy final value:", strategy_value_eval.iloc[-1, 0])
print("Benchmark final value:", benchmark_value_eval.iloc[-1, 0])

# ==========================================
# 8. VISUALIZE PORTFOLIO PERFORMANCE
# ==========================================

plt.figure(figsize=(14, 7))

plt.plot(strategy_value_eval.index, strategy_value_eval, label="Moving Average Strategy")
plt.plot(benchmark_value_eval.index, benchmark_value_eval, label="Buy and Hold SPY")

plt.title("Moving Average Strategy vs. Buy and Hold")
plt.xlabel("Date")
plt.ylabel("Portfolio Value ($)")
plt.legend()
plt.grid(True)
plt.tight_layout()
# plt.show()

# ==========================================
# 9. CALCULATE PERFORMANCE METRICS
# ==========================================

TRADING_DAYS = 252

# 1. Annualized return
strategy_annual_return = (strategy_value_eval.iloc[-1, 0]/INITIAL)**(252/len(strategy_value_eval)) - 1
benchmark_annual_return = (benchmark_value_eval.iloc[-1, 0]/INITIAL)**(252/len(benchmark_value_eval)) - 1


# 2. Annualized volatility
strategy_daily_volatility = strategy_returns_eval.std()
benchmark_daily_volatility = benchmark_returns_eval.std()
strategy_volatility = strategy_daily_volatility * math.sqrt(252)
benchmark_volatility = benchmark_daily_volatility * math.sqrt(252)


# 3. Sharpe ratio (assume risk-free rate = 0)
strategy_sharpe = math.sqrt(252) * (strategy_returns_eval.mean()/strategy_returns_eval.std())
benchmark_sharpe = math.sqrt(252) * (benchmark_returns_eval.mean()/benchmark_returns_eval.std())


# 4. Maximum drawdown

# Calculate running portfolio peaks
strategy_peak = strategy_value_eval.cummax()
benchmark_peak = benchmark_value_eval.cummax()

# Calculate drawdown at each date
strategy_drawdown = strategy_value_eval / strategy_peak - 1
benchmark_drawdown = benchmark_value_eval / benchmark_peak - 1

# Find maximum drawdown
strategy_max_drawdown = strategy_drawdown.min()
benchmark_max_drawdown = benchmark_drawdown.min()


# ==========================================
# 10. PRINT RESULTS
# ==========================================

print("\n========== PERFORMANCE COMPARISON ==========")

print("Annualized Return:")
print("Strategy:", strategy_annual_return)
print("Benchmark:", benchmark_annual_return)

print("\nAnnualized Volatility:")
print("Strategy:", strategy_volatility.iloc[0])
print("Benchmark:", benchmark_volatility.iloc[0])

print("\nSharpe Ratio:")
print("Strategy:", strategy_sharpe.iloc[0])
print("Benchmark:", benchmark_sharpe.iloc[0])

print("\nMaximum Drawdown:")
print("Strategy:", strategy_max_drawdown.iloc[0] * 100, "%")
print("Benchmark:", benchmark_max_drawdown.iloc[0] * 100, "%")
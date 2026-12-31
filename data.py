import yfinance as yf
import pandas as pd

# ==========================================
# 2. DEFINE PARAMETERS
# ==========================================

TICKERS = ["SPY"]
START = "2020-01-01"
END = ""

# ==========================================
# 3. DOWNLOAD HISTORICAL DATA
# ==========================================

data = yf.download(tickers=TICKERS, start=START, auto_adjust=True)

# ==========================================
# 4. INSPECT THE DATA
# ==========================================

# # Display the first 5 rows
# print(data.head(n=5))
# print('\n')

# # Display the last 5 rows
# print(data.tail(n=5))
# print('\n')

# # Display the dimensions of the dataset
# print(data.shape)
# print('\n')

# # Display the column names
# print(data.columns)
# print('\n')

# ==========================================
# 5. BASIC DATA INFORMATION
# ==========================================

# Display the data types of each column
# print(data.dtypes)
# print('\n')

# # Display basic statistical information about the dataset
# print(data.describe())
# print('\n')

# ==========================================
# 6. DATA VALIDATION
# ==========================================

# ==========================================
# 6. DATA VALIDATION
# ==========================================

# Count missing values in each column
print("Missing values:")
print(data.isna().sum())
print('\n')

# Identify rows containing missing values
print("Rows containing missing values:")
print(data[data.isna().any(axis=1)])
print('\n')

# Check for duplicate dates
print("Number of duplicate dates:")
print(data.index.duplicated().sum())
print('\n')

# Check whether dates are in chronological order
print("Dates in chronological order:")
print(data.index.is_monotonic_increasing)
print('\n')

# Remove rows with missing price information
# Store the cleaned dataset separately as 'clean_data'
clean_data = data.dropna(subset=[
    ("Close", "SPY"),
    ("High", "SPY"),
    ("Low", "SPY"),
    ("Open", "SPY")
])

# Display the dimensions of the cleaned dataset
print("Cleaned dataset dimensions:")
print(clean_data.shape)
print('\n')

print("Missing values after cleaning:")
print(clean_data.isna().sum())
print('\n')

# ==========================================
# 7. CALCULATE DAILY RETURNS
# ==========================================

# Extract adjusted closing prices from clean_data
closing_prices = clean_data['Close']

# Calculate daily percentage returns using pct_change()
# Store the result as 'daily_returns'
daily_returns = closing_prices.pct_change(fill_method=None)

# Display the first 10 daily returns
print(daily_returns.head(n=10))
print('\n')

# Calculate average daily return
print("Average daily return: \n", daily_returns.mean())
print('\n')

# Calculate standard deviation of daily returns
print("Standard deviation of daily returns: \n" , daily_returns.std())
print('\n')

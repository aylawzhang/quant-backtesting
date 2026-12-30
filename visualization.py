import pandas as pd
import matplotlib.pyplot as plt

from data import clean_data, daily_returns

# ==========================================
# 1. HISTORICAL CLOSING PRICE
# ==========================================

plt.figure()
plt.plot(clean_data.index, clean_data['Close'])
plt.title("SPY Adjusted Closing Price")
plt.ylabel("Adjusted Closing Price")
plt.xlabel("Date")
plt.grid(True)
plt.tight_layout()
plt.show()


# ==========================================
# 2. DAILY RETURNS
# ==========================================

plt.figure()
plt.plot(daily_returns.index, daily_returns*100)
plt.axhline(y=0)
plt.title("Daily Returns of SPY")
plt.ylabel("Daily Returns (%)")
plt.xlabel("Date")
plt.grid(True)
plt.tight_layout()
plt.show()
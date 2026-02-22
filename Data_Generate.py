import pandas as pd
import numpy as np

np.random.seed(42)

rows = 10000

# FIXED HERE ↓
timestamps = pd.date_range(
    start="2023-01-01",
    periods=rows,
    freq="min"   # minute frequency (NEW pandas format)
)

price = np.cumsum(np.random.normal(0, 1, rows)) + 20000

data = pd.DataFrame({
    "timestamp": timestamps,
    "open": price + np.random.normal(0, 5, rows),
    "high": price + np.random.uniform(1, 10, rows),
    "low": price - np.random.uniform(1, 10, rows),
    "close": price,
    "volume_btc": np.random.uniform(0.1, 5, rows),
    "volume_usd": np.random.uniform(1000, 50000, rows),
})

data.to_csv("data.csv", index=False)

print("✅ data.csv created successfully!")
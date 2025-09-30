"""
Lightweight reproducible script for the time-series analysis.
Run: python time_series_analysis.py
This script assumes the CSV is in the same folder as the script or adjust the path.
"""
import pandas as pd
from statsmodels.tsa.seasonal import seasonal_decompose
import matplotlib.pyplot as plt

df = pd.read_csv("/mnt/data/2) Stock Prices Data Set.csv")
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df = df.dropna(subset=["date"]).set_index("date").sort_index()
series = df["close"].astype(float)

series.plot(title="Time series (close)")
plt.savefig("time_series_raw_from_script.png")
plt.close()

# move avg
for w in [7,30,90]:
    series.rolling(window=w, min_periods=1).mean().plot(label=f"MA {w}")
plt.legend()
plt.savefig("moving_averages_from_script.png")
plt.close()

# decomposition (period 30)
res = seasonal_decompose(series, model='additive', period=30, extrapolate_trend='freq')
res.plot().savefig("decomposition_from_script.png")

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Date": [
        "2025-01-01", "2025-01-02", "2025-01-03",
        "2025-01-04", "2025-01-05", "2025-01-06",
        "2025-01-07", "2025-01-08", "2025-01-09",
        "2025-01-10"
    ],
    
    "Stock_Price": [100, 105, 102, 108, 115, 110, 120, 118, 125, 130]
}

df = pd.DataFrame(data)
df["Date"] = pd.to_datetime(df["Date"])

df["Moving_Avg"] = df["Stock_Price"].rolling(window=3).mean()

peak = df["Stock_Price"].max()
drop = df["Stock_Price"].min()

peak_date = df[df["Stock_Price"] == peak]["Date"].values[0]
drop_date = df[df["Stock_Price"] == drop]["Date"].values[0]

print("Highest Stock Price :", peak)
print("Highest Price Date  :", peak_date)

print("Lowest Stock Price  :", drop)
print("Lowest Price Date   :", drop_date)

volatility = df["Stock_Price"].std()
print("Volatility (Std Dev):", volatility)

plt.figure(figsize=(10,5))
plt.plot(df["Date"], df["Stock_Price"],
         marker='o', label="Stock Price")
plt.plot(df["Date"], df["Moving_Avg"],
         linestyle='--', label="Moving Average")
plt.scatter(peak_date, peak, label="Peak")
plt.scatter(drop_date, drop, label="Drop")
plt.title("Stock Price Time-Series Analysis")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()

plt.grid(True)
plt.show()

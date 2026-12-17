import pandas as pd
import numpy as np

# CSV file load
df = pd.read_csv("d:\\New folder (3)\\stock_data.csv")
# Basic information
print("Data loaded successfully!")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nData Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())
print("\n=== STOCK ANALYSIS ===")

print("\nBasic Statistics:")
print(df.describe())

print("\nHighest Close:")
print(df.loc[df["Sum of Close"].idxmax()])

print("\nLowest Close:")
print(df.loc[df["Sum of Close"].idxmin()])

print("\nAverage Close:")
print(df["Sum of Close"].mean())

print("\nAverage Volume:")
print(df["Sum of Volume"].mean())
print("\n=== STOCK ANALYSIS ===")

print("\nBasic Statistics:")
print(df.describe())

print("\nHighest Close:")
print(df.loc[df["Sum of Close"].idxmax()])

print("\nLowest Close:")
print(df.loc[df["Sum of Close"].idxmin()])

print("\nAverage Close:")
print(df["Sum of Close"].mean())

print("\nAverage Volume:")
print(df["Sum of Volume"].mean())
import matplotlib.pyplot as plt

# Close Price Graph
plt.figure(figsize=(10, 5))
plt.plot(df["Sum of Close"])
plt.title("Stock Close Price")
plt.xlabel("Record")
plt.ylabel("Close Price")
plt.grid(True)
plt.show()

# Volume Graph
plt.figure(figsize=(10, 5))
plt.plot(df["Sum of Volume"])
plt.title("Stock Trading Volume")
plt.xlabel("Record")
plt.ylabel("Volume")
plt.grid(True)
plt.show()
# Additional Stock Analysis Graphs

# 1. High vs Low Price
plt.figure(figsize=(10, 5))
plt.plot(df["Sum of High"], label="High")
plt.plot(df["Sum of Low"], label="Low")
plt.title("Stock High vs Low Price")
plt.xlabel("Record")
plt.ylabel("Price")
plt.legend()
plt.grid(True)
plt.show()

# 2. Intraday Change
plt.figure(figsize=(10, 5))
plt.plot(df["Sum of Intraday Change"])
plt.title("Intraday Change")
plt.xlabel("Record")
plt.ylabel("Change")
plt.grid(True)
plt.show()

# 3. Moving Average
plt.figure(figsize=(10, 5))
plt.plot(df["Sum of Close"], label="Close Price")
plt.plot(df["Sum of MA_7"], label="MA 7")
plt.plot(df["Sum of MA_14"], label="MA 14")
plt.title("Stock Price with Moving Averages")
plt.xlabel("Record")
plt.ylabel("Price")
plt.legend()
plt.grid(True)
plt.show()
# ==============================
# STOCK ANALYSIS DASHBOARD
# ==============================

import matplotlib.pyplot as plt

# Calculate important values
total_records = len(df)
highest_close = df["Sum of Close"].max()
lowest_close = df["Sum of Close"].min()
average_close = df["Sum of Close"].mean()
average_volume = df["Sum of Volume"].mean()

# Create dashboard
fig = plt.figure(figsize=(14, 10))
fig.suptitle("STOCK ANALYSIS DASHBOARD", fontsize=20, fontweight="bold")

# ----- KPI 1 -----
ax1 = plt.subplot(3, 3, 1)
ax1.axis("off")
ax1.text(0.5, 0.55, f"{total_records:,}",
         ha="center", va="center", fontsize=24, fontweight="bold")
ax1.text(0.5, 0.25, "Total Records",
         ha="center", va="center", fontsize=13)

# ----- KPI 2 -----
ax2 = plt.subplot(3, 3, 2)
ax2.axis("off")
ax2.text(0.5, 0.55, f"{highest_close:.2f}",
         ha="center", va="center", fontsize=24, fontweight="bold")
ax2.text(0.5, 0.25, "Highest Close",
         ha="center", va="center", fontsize=13)

# ----- KPI 3 -----
ax3 = plt.subplot(3, 3, 3)
ax3.axis("off")
ax3.text(0.5, 0.55, f"{lowest_close:.2f}",
         ha="center", va="center", fontsize=24, fontweight="bold")
ax3.text(0.5, 0.25, "Lowest Close",
         ha="center", va="center", fontsize=13)

# ----- Close Price -----
ax4 = plt.subplot(3, 3, 4)
ax4.plot(df["Sum of Close"])
ax4.set_title("Close Price")
ax4.set_xlabel("Record")
ax4.set_ylabel("Price")
ax4.grid(True)

# ----- Trading Volume -----
ax5 = plt.subplot(3, 3, 5)
ax5.plot(df["Sum of Volume"])
ax5.set_title("Trading Volume")
ax5.set_xlabel("Record")
ax5.set_ylabel("Volume")
ax5.grid(True)

# ----- Average values -----
ax6 = plt.subplot(3, 3, 6)
ax6.axis("off")
ax6.text(0.5, 0.65, f"Average Close\n{average_close:.2f}",
         ha="center", va="center", fontsize=17)
ax6.text(0.5, 0.30, f"Average Volume\n{average_volume:,.0f}",
         ha="center", va="center", fontsize=15)

# High vs Low Price
ax2 = plt.subplot(3, 3, 7)

ax2.plot(df["Sum of High"], label="High", linewidth=1)
ax2.plot(df["Sum of Low"], label="Low", linewidth=1)

ax2.set_title("High vs Low Price", pad=8)
ax2.set_xlabel("")
ax2.set_ylabel("Price")
ax2.legend()
ax2.grid(True, alpha=0.3)
# ----- Intraday Change -----
ax8 = plt.subplot(3, 3, 8)

intraday_change = df["Sum of Close"] - df["Sum of Open"]

ax8.plot(intraday_change)
ax8.axhline(0, linewidth=1)

ax8.set_title("Intraday Change")
ax8.set_xlabel("Record")
ax8.set_ylabel("Change")
ax8.grid(True)
# ----- Moving Average -----
ax9 = plt.subplot(3, 3, 9)

ma7 = df["Sum of Close"].rolling(7).mean()
ma14 = df["Sum of Close"].rolling(14).mean()

ax9.plot(df["Sum of Close"], label="Close Price")
ax9.plot(ma7, label="MA 7")
ax9.plot(ma14, label="MA 14")

ax9.set_title("Moving Averages")
ax9.set_xlabel("Record")
ax9.set_ylabel("Price")
ax9.legend()
ax9.grid(True)

plt.tight_layout()
plt.show()



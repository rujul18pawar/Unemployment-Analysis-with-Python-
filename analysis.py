
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("participation_rates.csv")

# Clean column names
df.columns = df.columns.str.strip()

# Convert date column
df.rename(columns={df.columns[0]: "Date"}, inplace=True)
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Convert state values to numeric
for column in df.columns[1:]:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove invalid dates
df.dropna(subset=["Date"], inplace=True)

# Calculate average participation rate
state_columns = df.columns[1:]
df["Average Participation Rate"] = df[state_columns].mean(axis=1)

print("Dataset Overview:")
print(df.head())

print("\nAverage Participation Rate:")
print(df["Average Participation Rate"].mean())

# Plot average participation over time
plt.figure(figsize=(12, 5))
plt.plot(
    df["Date"],
    df["Average Participation Rate"]
)
plt.title("Average US State Participation Rate Over Time")
plt.xlabel("Date")
plt.ylabel("Participation Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Compare state averages
state_averages = df[state_columns].mean().sort_values(ascending=False)

plt.figure(figsize=(14, 6))
state_averages.plot(kind="bar")
plt.title("Average Participation Rate by State")
plt.xlabel("US States")
plt.ylabel("Average Participation Rate (%)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

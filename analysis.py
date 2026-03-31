# Import pandas
import pandas as pd

# Read the participation_rates.csv file
df = pd.read_csv("participation_rates.csv")

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Unemployment_Rate_upto_11_2020.csv")

# Cleaning
df.columns = df.columns.str.strip()
df['Date'] = pd.to_datetime(df['Date'])
df.dropna(inplace=True)

# Plot
plt.figure(figsize=(10,5))
plt.plot(df['Date'], df['Estimated Unemployment Rate (%)'])
plt.title("Unemployment Rate Over Time")
plt.xticks(rotation=45)
plt.show()
# Sales Forecasting

import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("sales_data.csv")

# Convert date
df['Date'] = pd.to_datetime(df['Date'])

# Create time index
df['Day'] = range(len(df))

X = df[['Day']]
y = df['Sales']

# Train model
model = LinearRegression()
model.fit(X, y)

# Predict
future_days = pd.DataFrame({'Day': range(len(df), len(df)+30)})
forecast = model.predict(future_days)

# Plot results
plt.plot(df['Sales'], label="Actual Sales")
plt.plot(range(len(df), len(df)+30), forecast, label="Forecast")
plt.legend()
plt.title("Sales Forecast")
plt.show()
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_squared_error
from math import sqrt

# Generate synthetic sales data
np.random.seed(42)
dates = pd.date_range(start='2021-01-01', end='2023-12-31', freq='W')
sales = np.random.randint(50, 200, size=len(dates)) + np.sin(np.linspace(0, 10*np.pi, len(dates)))*50

df = pd.DataFrame({'Date': dates, 'Sales': sales})
df.set_index('Date', inplace=True)

# Split data into training and testing sets
train_size = int(len(df) * 0.8)
train, test = df.iloc[:train_size], df.iloc[train_size:]

# ARIMA Model
# Define the order (p, d, q) - these values can be optimized using techniques like AIC/BIC
p, d, q = 5, 1, 0 # Example order
model = ARIMA(train['Sales'], order=(p, d, q))
model_fit = model.fit()

# Make predictions on the test set
predictions = model_fit.forecast(steps=len(test))

# Evaluate the model
rmse = sqrt(mean_squared_error(test['Sales'], predictions))
print(f'RMSE: {rmse}')

# Plot the results
plt.figure(figsize=(12, 6))
plt.plot(train['Sales'], label='Training Data')
plt.plot(test['Sales'], label='Testing Data')
plt.plot(test.index, predictions, label='ARIMA Predictions', color='red')
plt.xlabel('Date')
plt.ylabel('Sales Volume')
plt.title('Sales Forecasting with ARIMA')
plt.legend()
plt.show()

# Future Forecasting (example: forecast next 12 weeks)
future_predictions = model_fit.forecast(steps=12)
future_dates = pd.date_range(start=df.index[-1], periods=13, freq='W')[1:] # Start from the week after the last data point

plt.figure(figsize=(12, 6))
plt.plot(df['Sales'], label='Historical Sales')
plt.plot(future_dates, future_predictions, label='Future Predictions', color='green')
plt.xlabel('Date')
plt.ylabel('Sales Volume')
plt.title('Future Sales Forecasting')
plt.legend()
plt.show()

future_df = pd.DataFrame({'Date': future_dates, 'Predicted_Sales': future_predictions})
future_df.set_index('Date', inplace=True)
print("\nFuture Sales Predictions:")
print(future_df)
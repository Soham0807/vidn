# Practical 9: Linear Regression Model

# 1. Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib

# 2. Create dataset
data = {
    'Size': [1400, 1600, 1700, 1875, 1100, 1550, 2350, 2450, 1425, 1700],
    'Price': [245000, 312000, 279000, 308000, 199000, 219000, 405000, 324000, 319000, 255000]
}

# 3. Convert to DataFrame
df = pd.DataFrame(data)
print("Dataset:\n", df)

# 4. Define input (X) and output (y)
X = df[['Size']]
y = df['Price']

# 5. Split data into train & test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 6. Train model
model = LinearRegression()
model.fit(X_train, y_train)

# 7. Evaluate model
y_pred = model.predict(X_test)
print("\nModel Evaluation Metrics:")
print("Mean Absolute Error:", round(mean_absolute_error(y_test, y_pred), 2))
print("Mean Squared Error:", round(mean_squared_error(y_test, y_pred), 2))
print("R² Score:", round(r2_score(y_test, y_pred), 2))

# 8. Predict price for new size
new_size = 2000
predicted_price = model.predict([[new_size]])
print(f"\nPredicted price for a {new_size} sqft house: ${predicted_price[0]:,.2f}")

# 9. Save model
joblib.dump(model, 'house_price_model.pkl')
print("\nModel saved as 'house_price_model.pkl'")

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Load Diabetes dataset
diabetes = load_diabetes()
X = diabetes.data[:, 2].reshape(-1, 1)  # BMI
y = diabetes.target

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Total samples:", len(X))
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))

# Train Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict test scores
y_pred = model.predict(X_test)

print("\nSlope:", model.coef_[0])
print("Intercept:", model.intercept_)

# Display actual and predicted scores
print("\nActual Score   Predicted Score")
for a, p in zip(y_test[:5], y_pred[:5]):
    print(a, "          ", round(p, 2))

# Performance evaluation
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nMean Squared Error:", round(mse, 4))
print("R Squared Score:", round(r2, 4))

# Interpretation
print("\nInterpretation:")
print("MSE represents the average squared prediction error.")
print("Model explains", round(r2 * 100, 2),
      "% of variation in disease progression scores.")

# Plot regression line
plt.scatter(X_test, y_test, color='blue', label='Actual scores')
plt.plot(X_test, y_pred, color='red', label='Regression line')

plt.xlabel("BMI")
plt.ylabel("Disease Progression Score")
plt.title("Simple Linear Regression")
plt.legend()
plt.show()

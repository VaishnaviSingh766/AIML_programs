import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, accuracy_score, ConfusionMatrixDisplay

# Load dataset
data = pd.read_csv("User_Data.csv")

# Input and output
X = data[['Age', 'EstimatedSalary']]
y = data['Purchased']

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

# Feature scaling
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

# Train Logistic Regression model
model = LogisticRegression()
model.fit(X_train, y_train)

# Predict test data
y_pred = model.predict(X_test)

# Predict probability scores
print("Prediction Scores:\n", model.predict_proba(X_test)[:, 1])

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
print("\nConfusion Matrix:\n", cm)

# Accuracy and error rate
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy * 100, "%")
print("Error Rate:", (1 - accuracy) * 100, "%")

# Interpretation of results
TN, FP, FN, TP = cm.ravel()

print("\nInterpretation:")
print("Correctly predicted Not Purchased:", TN)
print("Correctly predicted Purchased:", TP)
print("Incorrectly predicted as Purchased:", FP)
print("Incorrectly predicted as Not Purchased:", FN)
print("Total Correct Predictions:", TN + TP)
print("Total Incorrect Predictions:", FP + FN)

# Visualize confusion matrix
ConfusionMatrixDisplay(
    cm, display_labels=['Not Purchased', 'Purchased']
).plot(cmap='Blues')

plt.title("Logistic Regression - Confusion Matrix")
plt.show()

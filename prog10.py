import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import *

# Load Iris dataset
iris = load_iris()
X, y = iris.data, iris.target

# Split dataset (80% training, 20% testing)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Total samples:", len(X))
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))

# Train Naive Bayes model
model = GaussianNB()
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Confusion matrix
cm = confusion_matrix(y_test, y_pred)
print("\nConfusion Matrix:\n", cm)

# Performance metrics
acc = accuracy_score(y_test, y_pred)
print("\nAccuracy:", acc * 100, "%")

print("\nClassification Report:\n",
      classification_report(y_test, y_pred,
                            target_names=iris.target_names))

# Correct and incorrect predictions
correct = sum(y_test == y_pred)
incorrect = sum(y_test != y_pred)

print("Correct predictions:", correct)
print("Incorrect predictions:", incorrect)
print("Error rate:", (1 - acc) * 100, "%")

# Plot confusion matrix
disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=iris.target_names
)

disp.plot(cmap="Blues")
plt.title("Naive Bayes - Confusion Matrix")
plt.show()

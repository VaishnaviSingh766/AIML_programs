import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.compose import *
from sklearn.preprocessing import *
from sklearn.tree import *
from sklearn.pipeline import *
from sklearn.metrics import *


# 1. Generate a sample telecom customer dataset


np.random.seed(42)

n = 1000

age = np.random.randint(18, 70, n)

plan = np.random.choice(
    ["Basic", "Standard", "Premium"], n
)

monthly_spend = np.random.randint(200, 2000, n)

support_tickets = np.random.randint(0, 10, n)

satisfaction = np.random.randint(1, 11, n)

# Generate churn probability
churn_score = (
    -2.0
    + 0.35 * support_tickets
    - 0.40 * satisfaction
    + 0.001 * monthly_spend
    + 0.4 * (plan == "Basic")
    - 0.3 * (plan == "Premium")
)

probability = 1 / (1 + np.exp(-churn_score))

churn = np.where(
    np.random.random(n) < probability,
    "Yes",
    "No"
)

# Create DataFrame
data = pd.DataFrame({
    "Customer_Age": age,
    "Subscription_Plan": plan,
    "Monthly_Spend": monthly_spend,
    "Support_Tickets": support_tickets,
    "Satisfaction_Score": satisfaction,
    "Churn": churn
})

print("\nFirst five records:")
print(data.head())

print("\nChurn distribution:")
print(data["Churn"].value_counts())


# 2. Separate input and output variables


X = data.drop("Churn", axis=1)
y = data["Churn"]

# Identify categorical and numerical features
categorical_features = ["Subscription_Plan"]

numerical_features = [
    "Customer_Age",
    "Monthly_Spend",
    "Support_Tickets",
    "Satisfaction_Score"
]


# 3. Preprocess categorical data


preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        ),
        (
            "numerical",
            "passthrough",
            numerical_features
        )
    ]
)


# 4. Split dataset into training and testing sets

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# 5. Create ID3-style Decision Tree


model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", DecisionTreeClassifier(
        criterion="entropy",
        max_depth=5,
        min_samples_split=10,
        min_samples_leaf=5,
        random_state=42
    ))
])


# 6. Train the model


model.fit(X_train, y_train)

print("\nModel training completed.")


# 7. Predict customer churn

y_pred = model.predict(X_test)


# 8. Evaluate model performance


print("\n--- MODEL PERFORMANCE ---")

print("Accuracy:",
      accuracy_score(y_test, y_pred))

print("Precision:",
      precision_score(y_test, y_pred, pos_label="Yes",
                      zero_division=0))

print("Recall:",
      recall_score(y_test, y_pred, pos_label="Yes",
                   zero_division=0))

print("F1 Score:",
      f1_score(y_test, y_pred, pos_label="Yes",
               zero_division=0))

print("\nClassification Report:")
print(classification_report(y_test, y_pred,
                            zero_division=0))


# 9. Confusion Matrix


cm = confusion_matrix(
    y_test,
    y_pred,
    labels=["No", "Yes"]
)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["No Churn", "Churn"]
)

disp.plot(cmap="Blues")
plt.title("Telecom Customer Churn - Confusion Matrix")
plt.show()


# 10. Visualize the complete Decision Tree


preprocessor_fitted = model.named_steps["preprocessor"]

feature_names = (
    preprocessor_fitted.get_feature_names_out()
)

tree_model = model.named_steps["classifier"]

plt.figure(figsize=(24, 12))

plot_tree(
    tree_model,
    feature_names=feature_names,
    class_names=tree_model.classes_,
    filled=True,
    rounded=True,
    fontsize=8
)

plt.title("Telecom Customer Churn Prediction Decision Tree")
plt.show()


# 11. Feature Importance


importance = pd.DataFrame({
    "Feature": feature_names,
    "Importance": tree_model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nFeature Importance:")
print(importance)

plt.figure(figsize=(10, 5))

plt.barh(
    importance["Feature"],
    importance["Importance"]
)

plt.xlabel("Feature Importance")
plt.ylabel("Features")
plt.title("Importance of Input Features")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()


# 12. Display sample predictions


results = X_test.copy()

results["Actual_Churn"] = y_test
results["Predicted_Churn"] = y_pred

print("\nSample Predictions:")
print(results.head(10))


# 13. Predict a new customer's churn


new_customer = pd.DataFrame([{
    "Customer_Age": 35,
    "Subscription_Plan": "Basic",
    "Monthly_Spend": 1500,
    "Support_Tickets": 7,
    "Satisfaction_Score": 3
}])

prediction = model.predict(new_customer)

print("\nNew Customer Prediction:")

if prediction[0] == "Yes":
    print("Customer is likely to CHURN.")
else:
    print("Customer is likely to CONTINUE.")
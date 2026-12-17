import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis

# Load dataset
df = pd.read_csv("Iris.csv")

# Input and output
X = df.iloc[:, 1:5]
y = df['Species']

# Standardize data
X = StandardScaler().fit_transform(X)

# Apply LDA
lda = LinearDiscriminantAnalysis(n_components=2)
X_lda = lda.fit_transform(X, y)

# Display dataset shape
print("Original dataset shape:", X.shape)
print("Reduced dataset shape:", X_lda.shape)

# Display first 5 samples
print("\nFirst 5 samples after LDA:")
print(X_lda[:5])

# Explained variance ratio
print("\nExplained Variance Ratio:")
print(lda.explained_variance_ratio_)

# Plot graph
for species in y.unique():
    plt.scatter(X_lda[y == species, 0],
                X_lda[y == species, 1],
                label=species)

plt.xlabel("Linear Discriminant 1")
plt.ylabel("Linear Discriminant 2")
plt.title("LDA - Dimensionality Reduction")
plt.legend()
plt.show()

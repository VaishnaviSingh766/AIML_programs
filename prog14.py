# PCA using IRIS Dataset

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# Load dataset
df = pd.read_csv("Iris.csv")

# Input and output
X = df.iloc[:, 1:5]
y = df['Species']

# Standardize data
X = StandardScaler().fit_transform(X)

# Apply PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)

# Display dataset shape
print("Original dataset shape:", X.shape)
print("Reduced dataset shape:", X_pca.shape)

# Display first 5 samples
print("\nFirst 5 samples after PCA:")
print(X_pca[:5])

# Explained variance ratio
print("\nExplained Variance Ratio:")
print(pca.explained_variance_ratio_)

print("Total Variance Retained:",
      sum(pca.explained_variance_ratio_) * 100, "%")

# Plot graph
for species in y.unique():
    plt.scatter(X_pca[y == species, 0],
                X_pca[y == species, 1],
                label=species)

plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("PCA - Dimensionality Reduction")
plt.legend()
plt.show()

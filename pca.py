# Practical 12: PCA Feature Extraction

# 1. Import libraries
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

# 2. Load dataset (Iris)
iris = load_iris()
X = iris.data
y = iris.target

# 3. Convert to DataFrame for clarity
df = pd.DataFrame(X, columns=iris.feature_names)
print("Original Dataset:\n", df.head())

# 4. Standardize the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 5. Apply PCA (reduce to 2 components)
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

# 6. Create new DataFrame with PCA results
pca_df = pd.DataFrame(data=X_pca, columns=['PC1', 'PC2'])
pca_df['Target'] = y
print("\nPCA Transformed Data:\n", pca_df.head())

# 7. Plot the PCA result
plt.figure(figsize=(6,5))
plt.scatter(pca_df['PC1'], pca_df['PC2'], c=y, cmap='rainbow', s=50)
plt.title('PCA - Iris Dataset (2 Components)')
plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.show()

# 8. Explained variance ratio
print("\nExplained Variance Ratio:", pca.explained_variance_ratio_)
print("Total Variance Explained:", sum(pca.explained_variance_ratio_))

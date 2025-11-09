# Practical 11: Implement K-Means Clustering

# 1. Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# 2. Load dataset
df = pd.read_csv("sales_data_sample.csv", encoding='latin')
print("First few rows:\n", df.head())  # Display sample rows
print("\nData Types:\n", df.dtypes)

# 3. Select features for clustering (change indices as per dataset)
X = df.iloc[:, [3, 4]].values

# 4. Find optimal number of clusters using Elbow Method
wcss = []
for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, init="k-means++", random_state=42)
    kmeans.fit(X)
    wcss.append(kmeans.inertia_)

# 5. Plot Elbow graph (unscaled data)
plt.plot(range(1, 11), wcss, 'bx-')
plt.title("Elbow Method (Unscaled Data)")
plt.xlabel("Number of Clusters (k)")
plt.ylabel("WCSS")
plt.show()

# 6. Dataset summary
print("\nStatistical Summary:\n", df.describe())

# 7. Scale the features
scaler = StandardScaler()
scaled_X = scaler.fit_transform(X)

# 8. Recalculate WCSS for scaled data
wcss_scaled = []
for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, init="k-means++", random_state=42)
    kmeans.fit(scaled_X)
    wcss_scaled.append(kmeans.inertia_)

# 9. Plot Elbow graph (scaled data)
plt.plot(range(1, 11), wcss_scaled, 'bx-')
plt.title("Elbow Method (Scaled Data)")
plt.xlabel("Number of Clusters (k)")
plt.ylabel("WCSS")
plt.show()

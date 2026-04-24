# Assignment (18/03/2026) - Customer Segmentation
# K-Means clustering on mall dataset

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# Step 1: Sample dataset
data = {
    "CustomerID": [1,2,3,4,5,6,7,8,9,10],
    "Age": [19,21,20,23,31,35,40,45,52,60],
    "AnnualIncome": [15,16,17,18,25,30,40,50,60,70],
    "SpendingScore": [39,81,6,77,40,60,20,15,10,5]
}
df = pd.DataFrame(data)

# Step 2: Select features (Income & Spending Score)
X = df[["AnnualIncome", "SpendingScore"]]

# Step 3: Apply K-Means clustering
kmeans = KMeans(n_clusters=3, random_state=42)
df["Cluster"] = kmeans.fit_predict(X)

# Step 4: Visualize clusters
plt.scatter(df["AnnualIncome"], df["SpendingScore"], c=df["Cluster"], cmap="rainbow")
plt.xlabel("Annual Income (₹000s)")
plt.ylabel("Spending Score (1-100)")
plt.title("Customer Segmentation using K-Means")
plt.show()

print(df)

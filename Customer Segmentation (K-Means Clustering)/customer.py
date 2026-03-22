# Customer Segmentation

import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("customers.csv")

# Select relevant features
X = df[['Annual_Income', 'Spending_Score']]

# Apply KMeans
kmeans = KMeans(n_clusters=3)
df['Segment'] = kmeans.fit_predict(X)

print(df.head())

# Visualization
plt.scatter(df['Annual_Income'], df['Spending_Score'], c=df['Segment'])
plt.xlabel("Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation")
plt.show()
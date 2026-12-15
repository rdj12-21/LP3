import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.preprocessing import StandardScaler
from scipy.cluster.hierarchy import dendrogram, linkage

# load and prepare data
df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
df = df.select_dtypes(include=['int64', 'float64'])
df = df.dropna()

sc = StandardScaler()
data = sc.fit_transform(df)

# elbow method
wcss = []
for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, random_state=42, n_init=10)
    kmeans.fit(data)
    wcss.append(kmeans.inertia_)

plt.plot(range(1, 11), wcss, marker='o')
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")
plt.title("Elbow Method")
plt.show()

# k-means clustering
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df['KMeans_Cluster'] = kmeans.fit_predict(data)
print("K-Means clusters:")
print(df['KMeans_Cluster'].value_counts())
print("Cluster Centers:")
print(kmeans.cluster_centers_)

# hierarchical clustering: dendrogram on 200 rows
Z = linkage(data[:200], method='ward')
dendrogram(Z)
plt.title("Dendrogram")
plt.xlabel("Data points")
plt.ylabel("Distance")
plt.show()

# hierarchical clustering: 3 clusters
hc = AgglomerativeClustering(n_clusters=3)
df['HC_Cluster'] = hc.fit_predict(data)
print("Hierarchical clusters:")
print(df['HC_Cluster'].value_counts())

print(df.head())
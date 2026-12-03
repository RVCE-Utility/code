import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import confusion_matrix

iris = load_iris()
X = iris.data
y = iris.target

scaler = StandardScaler()
X = scaler.fit_transform(X)

K = 5
np.random.seed(42)
random_indices = np.random.choice(len(X), K, replace=False)
centroids = X[random_indices]

while True:
    clusters = []
    for point in X:
        distances = []
        for centroid in centroids:
            distance = np.sqrt(np.sum((point - centroid) ** 2))
            distances.append(distance)
        clusters.append(np.argmin(distances))
    clusters = np.array(clusters)

    new_centroids = []
    for k in range(K):
        cluster_points = X[clusters == k]
        if len(cluster_points) > 0:
            new_centroid = np.mean(cluster_points, axis=0)
        else:
            new_centroid = centroids[k]
        new_centroids.append(new_centroid)
    new_centroids = np.array(new_centroids)

    if np.allclose(centroids, new_centroids):
        break
    centroids = new_centroids

print("Final Centroids:")
print(centroids)
print("\nCluster Assignments:")
for k in range(K):
    print("\nCluster", k + 1)
    print(X[clusters == k])
print("\nNumber of data points in each cluster:")
for k in range(K):
    print("Cluster", k + 1, ":", np.sum(clusters == k))

predicted_labels = np.zeros_like(clusters)
for k in range(K):
    mask = (clusters == k)
    if np.any(mask):
        predicted_labels[mask] = np.bincount(y[mask]).argmax()

print("\nConfusion Matrix:")
print(confusion_matrix(y, predicted_labels))

plt.figure(figsize=(8, 5))
for k in range(K):
    plt.scatter(
        X[clusters == k, 0],
        X[clusters == k, 1],
        label="Cluster " + str(k + 1)
    )
plt.scatter(
    centroids[:, 0],
    centroids[:, 1],
    marker='X',
    s=200,
    color='black',
    label='Centroids'
)
plt.xlabel("Sepal Length (Standardized)")
plt.ylabel("Sepal Width (Standardized)")
plt.title("K-Means Clustering on Iris Dataset")
plt.legend()
plt.show()

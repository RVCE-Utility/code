import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix
from collections import Counter

iris = load_iris()
X = iris.data
y = iris.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

def knn(X_train, y_train, X_test, k):
    predictions = []
    for test_point in X_test:
        distances = np.sqrt(
            np.sum((X_train - test_point) ** 2, axis=1)
        )
        nearest_indices = np.argsort(distances)[:k]
        nearest_labels = y_train[nearest_indices]
        most_common = Counter(nearest_labels).most_common(1)
        predictions.append(most_common[0][0])
    return np.array(predictions)

k = 3
y_pred = knn(X_train, y_train, X_test, k)
accuracy = np.mean(y_pred == y_test) * 100
cm = confusion_matrix(y_test, y_pred)

print("Actual values:", y_test)
print("Predicted values:", y_pred)
print("Accuracy:", accuracy, "%")
print("Confusion Matrix:\n", cm)

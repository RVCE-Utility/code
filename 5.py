import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score

iris = load_iris()
X = iris.data[:100]
y = iris.target[:100]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

num_samples, num_features = X_train.shape
weights = np.zeros(num_features)
bias = 0.0
learning_rate = 0.1
epochs = 1000

for _ in range(epochs):
    linear_score = np.dot(X_train, weights) + bias
    probabilities = 1 / (1 + np.exp(-linear_score))
    errors = probabilities - y_train
    weights -= learning_rate * np.dot(X_train.T, errors) / num_samples
    bias -= learning_rate * np.mean(errors)

test_scores = np.dot(X_test, weights) + bias
test_probabilities = 1 / (1 + np.exp(-test_scores))
predictions = (test_probabilities >= 0.5).astype(int)

accuracy = np.mean(predictions == y_test)
precision = precision_score(y_test, predictions)
recall = recall_score(y_test, predictions)
f1 = f1_score(y_test, predictions)
cm = confusion_matrix(y_test, predictions)

print(f"Accuracy: {accuracy * 100:.2f}%")
print(f"Precision: {precision * 100:.2f}%")
print(f"Recall: {recall * 100:.2f}%")
print(f"F1-score: {f1 * 100:.2f}%")
print("Confusion Matrix:\n", cm)

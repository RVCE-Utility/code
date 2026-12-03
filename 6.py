import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42
)

class_means = []
class_variances = []
class_priors = []
for species in range(3):
    species_flowers = X_train[y_train == species]
    class_means.append(species_flowers.mean(axis=0))
    class_variances.append(species_flowers.var(axis=0))
    class_priors.append(len(species_flowers) / len(X_train))

predictions = []
for flower in X_test:
    species_scores = []
    for species in range(3):
        mean = class_means[species]
        variance = class_variances[species]
        prior = class_priors[species]
        numerator = np.exp(-(flower - mean) ** 2 / (2 * variance))
        denominator = np.sqrt(2 * np.pi * variance)
        feature_probabilities = numerator / denominator
        total_score = prior * np.prod(feature_probabilities)
        species_scores.append(total_score)
    best_species = np.argmax(species_scores)
    predictions.append(best_species)

cm = confusion_matrix(y_test, predictions)
accuracy = np.mean(predictions == y_test)
print(f"Accuracy: {accuracy * 100:.2f}%")
print("Confusion Matrix:\n", cm)

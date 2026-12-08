
import numpy as np

X = np.array([
    [90, 120, 170],
    [150, 120, 170],
    [150, 120, 230],
    [90, 120, 230],
    [130, 120, 180]
])

y = np.array([0, 1, 0, 1, 1])


def train_predict(X_data, y_data):

    def build_tree(X, y, depth=0):

        if len(set(y)) == 1:
            return int(y[0])

        if depth >= 5:
            return int(np.bincount(y).argmax())

        best_gini = float("inf")
        best_split = None

        for feature in range(X.shape[1]):

            values = np.unique(X[:, feature])

            for j in range(len(values) - 1):

                threshold = (values[j] + values[j+1]) / 2

                left = X[:, feature] <= threshold
                right = ~left

                if not np.any(left) or not np.any(right):
                    continue

                def gini(labels):
                    probabilities = np.bincount(
                        labels, minlength=2
                    ) / len(labels)

                    return 1 - np.sum(probabilities ** 2)

                score = (
                    np.sum(left) * gini(y[left]) +
                    np.sum(right) * gini(y[right])
                ) / len(y)

                if score < best_gini:
                    best_gini = score
                    best_split = (feature, threshold)

        if best_split is None:
            return int(np.bincount(y).argmax())

        feature, threshold = best_split

        left = X[:, feature] <= threshold
        right = ~left

        return (
            feature,
            threshold,
            build_tree(X[left], y[left], depth + 1),
            build_tree(X[right], y[right], depth + 1)
        )

    def predict(tree, row):

        if isinstance(tree, (int, np.integer)):
            return int(tree)

        feature, threshold, left, right = tree

        if row[feature] <= threshold:
            return predict(left, row)

        return predict(right, row)

    tree = build_tree(X_data, y_data)

    return np.array([
        predict(tree, row) for row in X_data
    ])


def fitness_function(position):

    selected = np.where(position == 1)[0]

    if len(selected) == 0:
        return 0

    X_selected = X[:, selected]

    predictions = train_predict(X_selected, y)

    accuracy = np.mean(predictions == y)

    return accuracy - (0.01 * len(selected))


np.random.seed(42)

n_particles = 12
n_features = 3
iterations = 30

positions = np.random.randint(
    0, 2, (n_particles, n_features)
)

positions[0] = [1, 0, 1]

velocities = np.random.uniform(
    -1, 1, (n_particles, n_features)
)

personal_best = positions.copy()

personal_best_fitness = np.array([
    fitness_function(p) for p in positions
])

best_index = np.argmax(personal_best_fitness)

global_best = personal_best[best_index].copy()

global_best_fitness = personal_best_fitness[best_index]


w = 0.7
c1 = 1.5
c2 = 1.5

for iteration in range(iterations):

    for i in range(n_particles):

        r1 = np.random.rand(n_features)
        r2 = np.random.rand(n_features)

        velocities[i] = (
            w * velocities[i]
            + c1 * r1 * (personal_best[i] - positions[i])
            + c2 * r2 * (global_best - positions[i])
        )

        probability = 1 / (1 + np.exp(-velocities[i]))

        positions[i] = (
            np.random.rand(n_features) < probability
        ).astype(int)

        current_fitness = fitness_function(positions[i])

        if current_fitness > personal_best_fitness[i]:

            personal_best[i] = positions[i].copy()
            personal_best_fitness[i] = current_fitness

        if current_fitness > global_best_fitness:

            global_best = positions[i].copy()
            global_best_fitness = current_fitness


selected_features = np.where(global_best == 1)[0]

X_optimized = X[:, selected_features]

predictions = train_predict(X_optimized, y)

correct = np.sum(predictions == y)

print("Nandini Mani Manuballa")
print("1WA24CS179")

print("\n========== PSO RESULTS ==========")

print("Best Features:", global_best.tolist())

print("Fitness Score:", str(correct) + "/" + str(len(y)))

print("\nDisease Classification:")

for i, prediction in enumerate(predictions):

    if prediction == 0:
        print("Patient", i+1, ": Healthy")
    else:
        print("Patient", i+1, ": Disease Detected")

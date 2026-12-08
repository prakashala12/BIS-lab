
import random

distance = [
    [0, 10, 20, 50],
    [10, 0, 50, 20],
    [20, 50, 0, 30],
    [50, 20, 30, 0]
]

n = len(distance)

n_ants = 20
iterations = 100

alpha = 1
beta = 3
evaporation = 0.5
Q = 100

pheromone = [
    [1.0 if i != j else 0 for j in range(n)]
    for i in range(n)
]

best_route = None
best_distance = float('inf')

random.seed(42)

for iteration in range(iterations):

    all_routes = []

    for ant in range(n_ants):

        route = [0]
        unvisited = set(range(1, n))

        while unvisited:

            current = route[-1]
            cities = sorted(unvisited)

            probabilities = []

            for city in cities:

                p = (pheromone[current][city] ** alpha) * (
                    (1 / distance[current][city]) ** beta
                )

                probabilities.append(p)

            total = sum(probabilities)

            probabilities = [
                p / total for p in probabilities
            ]

            next_city = random.choices(
                cities, weights=probabilities
            )[0]

            route.append(next_city)
            unvisited.remove(next_city)

        route.append(0)

        total_distance = sum(
            distance[route[i]][route[i+1]]
            for i in range(n)
        )

        all_routes.append((route, total_distance))

        if total_distance < best_distance:

            best_distance = total_distance
            best_route = route.copy()

    for i in range(n):
        for j in range(n):

            pheromone[i][j] *= (1 - evaporation)

    for route, total_distance in all_routes:

        deposit = Q / total_distance

        for i in range(n):

            a = route[i]
            b = route[i+1]

            pheromone[a][b] += deposit
            pheromone[b][a] += deposit

print("Nandini Mani Manuballa")
print("1WA24CS179")

print("========== ACO RESULTS ==========")

print("Best Route:", best_route)

print("Shortest Distance:", best_distance)

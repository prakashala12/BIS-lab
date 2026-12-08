import random
distance = {
    ('A', 'B'): 10, ('A', 'C'): 15, ('A', 'D'): 20,
    ('B', 'C'): 12, ('B', 'D'): 18,
    ('C', 'D'): 8
}
def get_distance(a, b):
    return distance.get((a, b), distance.get((b, a), 0))
n = 4
Pa = 0.25
max_iterations = 100
def fitness(route):
    total = 0
    for i in range(len(route) - 1):
        total += get_distance(route[i], route[i + 1])
    return total
nests = [
    ['A', 'B', 'C', 'D'],
    ['A', 'C', 'B', 'D'],
    ['A', 'D', 'B', 'C'],
    ['A', 'B', 'D', 'C']
]
for iteration in range(max_iterations):
    cuckoo = random.choice(nests).copy()
    i, j = random.sample(range(1, 4), 2)
    cuckoo[i], cuckoo[j] = cuckoo[j], cuckoo[i]
    selected = random.randrange(n)
    if fitness(cuckoo) < fitness(nests[selected]):
        nests[selected] = cuckoo
    number_to_abandon = max(1, int(Pa * n))
    nests.sort(key=fitness)
    for i in range(n - number_to_abandon, n):
        new_route = ['A'] + random.sample(['B', 'C', 'D'], 3)
        nests[i] = new_route
    nests.sort(key=fitness)
best_route = min(nests, key=fitness)
print("Best Delivery Route:", " -> ".join(best_route))
print("Minimum Distance:", fitness(best_route), "km")

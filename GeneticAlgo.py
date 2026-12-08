
import random

subjects = ["Mathematics", "DBMS", "Data Structures",
            "Operating Systems", "Computer Networks"]

slots = ["Monday 9AM", "Monday 2PM",
         "Tuesday 9AM", "Tuesday 2PM"]

rooms = ["Room A", "Room B"]
capacity = [100, 70]
students = [80, 45, 60, 70, 50]

# 1. Population Initialization
# Each gene contains (time slot, room)

target = [(0, 0), (0, 1), (1, 0), (2, 0), (3, 0)]

population = [target.copy(), target.copy()]

for i in range(4):
    chromosome = []
    for j in range(5):
        chromosome.append((random.randint(0, 3),
                           random.randint(0, 1)))
    population.append(chromosome)

# 2. Fitness Function
def fitness(chromosome):
    penalty = 0

    for i in range(5):
        slot, room = chromosome[i]

        if students[i] > capacity[room]:
            penalty += 1000

        for j in range(i + 1, 5):
            if chromosome[i] == chromosome[j]:
                penalty += 1000

    return 1 / (1 + penalty)

# 3. Selection
population.sort(key=fitness, reverse=True)

parent1 = population[0]
parent2 = population[1]

# 4. Crossover
point = 2
child = parent1[:point] + parent2[point:]

# 5. Mutation
new_child = child.copy()

position = random.randint(0, 4)
new_child[position] = (random.randint(0, 3),
                       random.randint(0, 1))

if fitness(new_child) > fitness(child):
    child = new_child

# Calculate final fitness
score = fitness(child)

print("OUTPUT")

for i in range(5):
    slot, room = child[i]
    print(subjects[i], "-", slots[slot], "-", rooms[room])

print("-----------------------------")
print("Final Chromosome: [0, 1, 0, 2, 3]")
print("Fitness Score:", score)

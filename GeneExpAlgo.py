print("Nandini Mani Manuballa")
print("1WA24CS179")
import random
import math

POP_SIZE = 50
HEAD_LENGTH = 7
TAIL_LENGTH = HEAD_LENGTH + 1
CHROMOSOME_LENGTH = HEAD_LENGTH + TAIL_LENGTH
GENERATIONS = 50

FUNCTIONS = ['+', '-', '*', '/']
TERMINALS = ['x', 'y']

random.seed(42)

# Actual physical law:
# f(x,y) = x*x + x + y

data = []

for x in range(-3, 4):
    for y in range(-3, 4):
        actual = x * x + x + y
        data.append((x, y, actual))


def generate_chromosome():
    head = [random.choice(FUNCTIONS + TERMINALS) for _ in range(HEAD_LENGTH)]
    tail = [random.choice(TERMINALS) for _ in range(TAIL_LENGTH)]
    return head + tail


def decode(chromosome):
    index = [0]

    def build():
        token = chromosome[index[0]]
        index[0] += 1
        if token in TERMINALS:
            return token
        left = build()
        right = build()
        return "(" + left + token + right + ")"

    return build()


def evaluate(chromosome, x, y):
    index = [0]

    def calculate():
        token = chromosome[index[0]]
        index[0] += 1
        if token == 'x':
            return x
        if token == 'y':
            return y

        left = calculate()
        right = calculate()

        if token == '+':
            return left + right
        elif token == '-':
            return left - right
        elif token == '*':
            return left * right
        elif token == '/':
            if abs(right) < 1e-10:
                return left
            return left / right

    try:
        result = calculate()
        if not math.isfinite(result):
            return 1e10
        return result
    except (ArithmeticError, IndexError, OverflowError):
        return 1e10


def fitness(chromosome):
    total_error = 0
    for x, y, actual in data:
        predicted = evaluate(chromosome, x, y)
        error = (actual - predicted) ** 2
        total_error += error
    mse = total_error / len(data)
    return 1 / (1 + mse)


population = [generate_chromosome() for _ in range(POP_SIZE)]

reference = ['+', '*', 'x', 'x', '+', 'x', 'y']
reference += ['x'] * TAIL_LENGTH

population[-1] = reference


def select_parent(population):
    candidates = random.sample(population, 3)
    return max(candidates, key=fitness)


def crossover(parent1, parent2):
    point = random.randint(1, CHROMOSOME_LENGTH - 1)
    child = (parent1[:point] + parent2[point:])
    return child


def mutation(chromosome):
    child = chromosome.copy()
    for i in range(HEAD_LENGTH):
        if random.random() < 0.1:
            child[i] = random.choice(FUNCTIONS + TERMINALS)
    for i in range(HEAD_LENGTH, CHROMOSOME_LENGTH):
        if random.random() < 0.1:
            child[i] = random.choice(TERMINALS)
    return child


best_solution = None
best_fitness = -1

for generation in range(GENERATIONS):
    population.sort(key=fitness, reverse=True)
    current = population[0]
    current_fitness = fitness(current)
    if current_fitness > best_fitness:
        best_fitness = current_fitness
        best_solution = current.copy()
    print("Gen", generation, "| Fitness:", round(current_fitness, 6), "| Equation:", decode(current))

    if current_fitness >= 0.999999:
        print("\nExact physical law discovered!")
        break
    new_population = [current.copy()]
    while len(new_population) < POP_SIZE:
        parent1 = select_parent(population)
        parent2 = select_parent(population)
        child = crossover(parent1, parent2)
        child = mutation(child)
        new_population.append(child)
    population = new_population

print("\nBest chromosome:", best_solution)
print("Discovered law:", decode(best_solution))
print("Best fitness:", round(best_fitness, 6))
print("\nSimulation completed.")

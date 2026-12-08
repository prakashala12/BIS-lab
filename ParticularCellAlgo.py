print("Nandini Mani Manuballa")
print("1WA24CS179")
import math
from collections import defaultdict

# 0 = Empty space (.)
# 1 = Wall (#)
# 2 = Exit (E)
# 3 = Person (P)

grid = [
    [0, 0, 0, 0, 2],
    [0, 3, 0, 3, 0],
    [0, 0, 1, 0, 0],
    [3, 0, 0, 3, 0],
    [0, 0, 0, 0, 0]
]

Tmax = 20

# Find exit coordinate
rows = len(grid)
cols = len(grid[0])

exit_pos = None

for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 2:
            exit_pos = (r, c)

# Four possible movements
directions = [
    (-1, 0),  # Up
    (1, 0),   # Down
    (0, -1),  # Left
    (0, 1)    # Right
]

# Calculate Euclidean distance
def distance(r, c):
    er, ec = exit_pos
    return math.sqrt((r - er)**2 + (c - ec)**2)


# Display grid
def display(grid):
    symbols = {
        0: ".",
        1: "#",
        2: "E",
        3: "P"
    }

    for row in grid:
        print(" ".join(symbols[cell] for cell in row))
    print()

people = []

for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 3:
            people.append((r, c))


print("Initial Grid:")
display(grid)

step = 0

while people and step < Tmax:
    proposals = defaultdict(list)
    for r, c in people:
        current_dist = distance(r, c)
        best_dist = current_dist
        best_cell = (r, c)

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] == 0 or grid[nr][nc] == 2:
                    new_dist = distance(nr, nc)
                    if new_dist < best_dist:
                        best_dist = new_dist
                        best_cell = (nr, nc)

        if best_cell != (r, c):
            proposals[best_cell].append((r, c))

    moves = {}
    for target, origins in proposals.items():
        winner = sorted(origins)[0]
        moves[winner] = target
    if not moves:
        print("No further movement possible.")
        break

    for origin in moves:
        r, c = origin
        grid[r][c] = 0
    new_people = []
    for person in people:
        if person in moves:
            nr, nc = moves[person]
            if grid[nr][nc] == 2:
                continue
            grid[nr][nc] = 3
            new_people.append((nr, nc))
        else:
            new_people.append(person)
    people = new_people
    step += 1
    print("Step:", step)
    display(grid)

print("Simulation completed.")
print("Total simulation steps:", step)
print("People remaining:", len(people))

if len(people) == 0:
    print("All people have evacuated successfully!")
elif step >= Tmax:
    print("Maximum simulation steps reached.")

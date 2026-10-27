import random
import math


def objective(x):
    return (x - 5) ** 2


current = 0
temperature = 100
cooling_rate = 0.95

best = current

while temperature > 0.01:

    neighbor = current + random.choice([-1, 1])

    difference = objective(neighbor) - objective(current)

    if difference < 0:
        current = neighbor

    elif random.random() < math.exp(-difference / temperature):
        current = neighbor

    if objective(current) < objective(best):
        best = current

    temperature *= cooling_rate

print("Optimal solution:", best)
print("Minimum value:", objective(best))

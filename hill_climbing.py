def objective(x):
    return -(x - 5) ** 2 + 25


def hill_climbing():
    current = 0

    while True:
        left = current - 1
        right = current + 1

        if objective(left) > objective(current):
            current = left

        elif objective(right) > objective(current):
            current = right

        else:
            break

        print("Current state:", current)

    return current


result = hill_climbing()

print("Optimal state:", result)
print("Maximum value:", objective(result))

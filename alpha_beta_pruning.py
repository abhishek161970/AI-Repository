import math

values = [3, 5, 6, 9, 1, 2, 0, -1]


def alpha_beta(depth, index, maximizing, alpha, beta):

    if depth == 3:
        return values[index]

    if maximizing:

        best = -math.inf

        for i in range(2):

            value = alpha_beta(
                depth + 1, index * 2 + i,
                False, alpha, beta
            )

            best = max(best, value)
            alpha = max(alpha, best)

            if beta <= alpha:
                print("Branch pruned")
                break

        return best

    else:

        best = math.inf

        for i in range(2):

            value = alpha_beta(
                depth + 1, index * 2 + i,
                True, alpha, beta
            )

            best = min(best, value)
            beta = min(beta, best)

            if beta <= alpha:
                print("Branch pruned")
                break

        return best


result = alpha_beta(
    0, 0, True, -math.inf, math.inf
)

print("Optimal value:", result)

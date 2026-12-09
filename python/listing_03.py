from scipy.optimize import linprog

cost = [2, 4, 4, 1, 2, 5, 6, 2]
capacity = [[1, 1, 0, 0, 0, 0, 0, 0],
            [0, 0, 1, 1, 0, 0, 0, 0],
            [0, 0, 0, 0, 1, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 1, 1]]
balance = [[1, 0, 1, 0, -1, -1, 0, 0],
           [0, 1, 0, 1, 0, 0, -1, -1],
           [0, 0, 0, 0, 1, 0, 1, 0],
           [0, 0, 0, 0, 0, 1, 0, 1]]
result = linprog(
    cost, A_ub=capacity, b_ub=[30, 30, 40, 35],
    A_eq=balance, b_eq=[0, 0, 25, 35],
    bounds=(0, None), method="highs",
)
if not result.success:
    raise RuntimeError(result.message)
print("Inbound:", result.x[:4].reshape(2, 2))
print("Outbound:", result.x[4:].reshape(2, 2))
print("Cost:", result.fun)

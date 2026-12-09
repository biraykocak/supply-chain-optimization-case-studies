from scipy.optimize import linprog

cost = [4, 8, 5, 7, 3, 6]
capacity_rows = [[1, 1, 1, 0, 0, 0],
                 [0, 0, 0, 1, 1, 1]]
demand_rows = [[1, 0, 0, 1, 0, 0],
               [0, 1, 0, 0, 1, 0],
               [0, 0, 1, 0, 0, 1]]
result = linprog(
    cost, A_ub=capacity_rows, b_ub=[40, 35],
    A_eq=demand_rows, b_eq=[20, 30, 25],
    bounds=(0, None), method="highs",
)
if not result.success:
    raise RuntimeError(result.message)
print("Shipments:", result.x.reshape(2, 3))
print("Cost:", result.fun)

from scipy.optimize import linprog

contribution = [45, 60]
capacity_use = [[2, 3], [2, 1]]
capacity = [120, 80]
demand = [(0, 45), (0, 35)]
result = linprog(
    [-c for c in contribution],
    A_ub=capacity_use,
    b_ub=capacity,
    bounds=demand,
    method="highs",
)
if not result.success:
    raise RuntimeError(result.message)
print("Lots:", result.x)
print("Contribution:", -result.fun)
print("Resource slack:", result.ineqlin.residual)
print("Resource values:", -result.ineqlin.marginals)

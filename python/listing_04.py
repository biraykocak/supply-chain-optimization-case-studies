from scipy.optimize import milp
from scipy.optimize import Bounds, LinearConstraint
from math import inf

cost = [8, 10, 9, 15]
rows = [[1, 1, 1, 0],
        [0, 0, 1, -50],
        [5, 1, 2, 0]]
constraints = LinearConstraint(
    rows, [100, -inf, -inf], [100, 0, 300]
)
result = milp(
    cost, integrality=[0, 0, 0, 1],
    bounds=Bounds([0]*4, [60, 70, 50, 1]),
    constraints=constraints,
    options={"mip_rel_gap": 0},
)
if not result.success:
    raise RuntimeError(result.message)
print("Lots and approval:", result.x)
print("Total cost:", result.fun)
print("Gap:", result.mip_gap)

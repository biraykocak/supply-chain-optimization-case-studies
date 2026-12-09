import numpy as np
from scipy.optimize import milp
from scipy.optimize import Bounds, LinearConstraint

coverage = [[1, 0, 0, 1], [1, 1, 0, 0],
            [0, 1, 1, 0], [0, 0, 1, 1]]
need = [4, 7, 6, 3]
cost = [90, 100, 80, 110]
result = milp(
    cost, integrality=np.ones(4),
    bounds=Bounds([0]*4, [8]*4),
    constraints=LinearConstraint(coverage, need, np.inf),
    options={"mip_rel_gap": 0},
)
if not result.success:
    raise RuntimeError(result.message)
print("Starts:", result.x)
print("Coverage:", np.array(coverage) @ result.x)
print("Cost:", result.fun)

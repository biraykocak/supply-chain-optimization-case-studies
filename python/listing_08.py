import numpy as np
from scipy.optimize import milp
from scipy.optimize import Bounds, LinearConstraint

# Order: make A/B, buy A/B, setup A/B.
cost = [4, 6, 10, 11, 12, 9]
balance = [[1, 0, 1, 0, 0, 0],
           [0, 1, 0, 1, 0, 0]]
limits = [[2, 3, 0, 0, 0, 0],
          [1, 0, 0, 0, -6, 0],
          [0, 1, 0, 0, 0, -5]]
result = milp(
    cost, integrality=[1]*6,
    bounds=Bounds([0]*6, [6, 5, 6, 5, 1, 1]),
    constraints=[LinearConstraint(balance, [6, 5], [6, 5]),
                 LinearConstraint(limits, -np.inf, [16, 0, 0])],
    options={"mip_rel_gap": 0},
)
if not result.success:
    raise RuntimeError(result.message)
print("Make, buy, setup:", result.x)
print("Cost:", result.fun)

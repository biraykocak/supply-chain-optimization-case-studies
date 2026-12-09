import numpy as np
from scipy.optimize import milp
from scipy.optimize import Bounds, LinearConstraint

costs = np.array([[2, 4, 7], [5, 2, 3], [6, 5, 1]])
demand = [4, 3, 5]
capacity = [8, 7, 6]
fixed = [20, 17, 13]
# Nine flows, then three binary site decisions.
balance = np.zeros((3, 12))
link = np.zeros((3, 12))
for j in range(3):
    balance[j, j:9:3] = 1
for i in range(3):
    link[i, 3*i:3*i+3] = 1
    link[i, 9+i] = -capacity[i]
result = milp(
    np.r_[costs.ravel(), fixed],
    integrality=[0]*9 + [1]*3,
    bounds=Bounds([0]*12, demand*3 + [1]*3),
    constraints=[LinearConstraint(balance, demand, demand),
                 LinearConstraint(link, -np.inf, 0)],
    options={"mip_rel_gap": 0},
)
if not result.success:
    raise RuntimeError(result.message)
print("Flows:", result.x[:9].reshape(3, 3))
print("Open:", result.x[9:])
print("Cost:", result.fun)

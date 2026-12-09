import numpy as np
from scipy.optimize import linprog

demand = np.array([4, 9, 5, 8])
n = len(demand)
balance = np.zeros((n, 3*n))
for t in range(n):
    balance[t, t] = 1
    balance[t, n+t] = 1
    balance[t, 2*n+t] = -1
    if t > 0:
        balance[t, 2*n+t-1] = 1
rhs = demand.copy()
rhs[0] -= 1  # initial inventory
bounds = ([(0, 7)]*n + [(0, 3)]*n
          + [(0, 4)]*(n-1) + [(1, 1)])
cost = [6]*n + [10]*n + [1]*n
result = linprog(cost, A_eq=balance, b_eq=rhs,
                 bounds=bounds, method="highs")
if not result.success:
    raise RuntimeError(result.message)
print(result.x.reshape(3, n).T)
print("Cost:", result.fun)

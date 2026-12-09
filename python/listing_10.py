import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
prob = np.array([.5,.3,.2])
capacity = [10,7,2]
# x = reservation; then (regular, reserved, spot) for each scenario.
c = np.r_[2, np.repeat(prob,3)*np.tile([2,4,10],3)]
rows, lo, hi = [], [], []
for s in range(3):
    balance = np.zeros(10)
    balance[1+3*s:4+3*s] = 1
    link = np.zeros(10)
    link[0], link[2+3*s] = -1, 1
    rows.extend([balance,link]); lo.extend([10,-np.inf]); hi.extend([10,0])
upper = [8]+[v for u in capacity for v in [u,8,10]]
r = milp(c, integrality=np.ones(10), bounds=Bounds([0]*10,upper),
         constraints=LinearConstraint(rows,lo,hi))
if not r.success:
    raise RuntimeError(r.message)
print('Reserve:', round(r.x[0]))
print('Scenario flows:', np.rint(r.x[1:]).astype(int).reshape(3,3))
print('Expected cost:', round(r.fun,2))

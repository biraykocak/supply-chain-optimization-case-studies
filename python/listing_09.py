import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
cost = np.array([4, 6, 9])
emissions = np.array([8, 3, 1])
capacity = [10, 6, 4]
for cap in [80, 50, 40, 22]:
    r = milp(cost, integrality=np.ones(3),
             bounds=Bounds([0]*3, capacity),
             constraints=LinearConstraint([[1,1,1], emissions],
                                          [10,-np.inf], [10,cap]))
    if not r.success:
        raise RuntimeError(r.message)
    x = np.rint(r.x).astype(int)
    print(cap, x.tolist(), int(cost@x), int(emissions@x))

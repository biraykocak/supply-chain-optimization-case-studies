import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
for gamma in [0,1,1.5,2]:
    # Maximum individual and total deviation, using dA >= dB.
    A = 3*min(1,gamma)
    B = 2*min(1,gamma)
    total = 3*min(1,gamma)+2*max(0,gamma-1)
    r = milp([3,4,5], integrality=[1,1,1],
             bounds=Bounds([0,0,0],[3,2,5]),
             constraints=LinearConstraint([[1,0,1],[0,1,1],[1,1,1]],
                                          [A,B,total],[np.inf]*3))
    if not r.success:
        raise RuntimeError(r.message)
    print(gamma, np.rint(r.x).astype(int).tolist(), round(r.fun,2))

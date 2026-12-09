import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
D = np.array([[[2,1],[1,1]],[[1,2],[2,1]],[[2,1],[1,2]]])
C = np.array([[4,4]]*3)
make_cost = [[2,4],[4,2]]
freight = [[1,3],[3,1]]
T,K,J = D.shape
P = 2
# Keys: (activity, period, plant, product, market); -1 = unused index.
keys = [(a,t,i,k,j) for a in ['m','x','I','y']
        for t in range(T) for i in range(P)
        for k in (range(K) if a!='y' else [-1])
        for j in (range(J) if a=='x' else [-1])]
idx = {key:n for n,key in enumerate(keys)}
c, ub, rows, lo, hi = [], [], [], [], []
for a,t,i,k,j in keys:
    if a=='m': c.append(make_cost[i][k]); ub.append(C[t,i])
    elif a=='x': c.append(freight[i][j]); ub.append(D[t,k,j])
    elif a=='I': c.append(1); ub.append(2 if t<T-1 else 0)
    else: c.append(3); ub.append(1)
def add(terms, lower, upper):
    row = np.zeros(len(keys))
    for key,value in terms:
        row[idx[key]] += value
    rows.append(row); lo.append(lower); hi.append(upper)
for t in range(T):
    for i in range(P):
        add([(('m',t,i,k,-1),1) for k in range(K)] +
            [(('y',t,i,-1,-1),-C[t,i])], -np.inf,0)
        for k in range(K):
            terms = [(('m',t,i,k,-1),1),(('I',t,i,k,-1),-1)]
            terms += [(('x',t,i,k,j),-1) for j in range(J)]
            if t: terms += [(('I',t-1,i,k,-1),1)]
            add(terms,0,0)
    for k in range(K):
        for j in range(J):
            add([(('x',t,i,k,j),1) for i in range(P)],D[t,k,j],D[t,k,j])
r = milp(c, integrality=np.ones(len(keys)),
         bounds=Bounds(np.zeros(len(keys)),ub),
         constraints=LinearConstraint(rows,lo,hi),options={'mip_rel_gap':0})
if not r.success:
    raise RuntimeError(r.message)
print('Cost:',round(r.fun,2),'Bound:',round(r.mip_dual_bound,2))
for t in range(T):
    print('Week',t+1,[(key,int(round(v))) for key,v in zip(keys,r.x)
                       if key[1]==t and v>1e-6])

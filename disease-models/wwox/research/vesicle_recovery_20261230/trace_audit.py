"""Full-vector identity screen in panels used. No assumption of the cause or which to exclude."""
from bms import a,b,col,series,row,np,write
from itertools import combinations,product
w=write('identical','sheet rows left right n')
vs=write('wt_trace','omit n_vehicle n_BMS vehicle_area BMS_area vehicle_168 BMS_168')
for name,R,D,k in [('Fig7a',5,60,35),('Fig7d',69,48,65)]:
 M=np.array([row(a,i,3,k) for i in range(R,R+D)]).T
 same=[(i,j) for i,j in combinations(range(k),2) if np.array_equal(M[i],M[j])]
 for i,j in same:w([name,R,col(i+3),col(j+3),D])
 if R!=69:continue
 assert all(34<=i<50<=j for i,j in same)
 t=series(a,'B',R,D)
 q=t>=52
 for s in [(),*product(*same),sum(same,())]:
    L=[[i for i in d if i not in s] for d in [range(34,50),range(50,65)]]
    z=np.stack([M[ids].mean(0) for ids in L])
    vs([','.join(col(i+3) for i in s) or 'none',*map(len,L),*np.round(np.trapezoid(z[:,q],t[q],axis=1)/136,6),*np.round(z[:,t==168].ravel(),6)])
for i,j in combinations([*range(22,27),*range(28,34),*range(35,40),*range(41,48)],2):
 if row(b,i,3,15)==row(b,j,3,15):w(['Fig8',i,i,j,15])

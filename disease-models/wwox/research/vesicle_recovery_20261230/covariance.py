"""Finite-sample outer bounds for missing first amplitudes in the source workbook Fig. 8f."""
from bms import u,write,np
v,b=u[2:4]
w=write('covariance','indices nV nB cv_cap v_average b_average even lower upper omit_min omit_max')
for j,label in [(1,'11_141'),(10,'101_141'),(14,'141')]:
    a,c=[d[:,j:].mean(1) for d in (v,b)]
    def f(x,y):return np.mean(x)/np.mean(y)
    om=[f(np.delete(a,i),c) for i in range(len(a))]+[f(a,np.delete(c,i)) for i in range(len(c))]
    for cap in (0,.25,.5,.75,1):
        # For unknown non-negative first amplitudes A with bounded population CV,
        # E(A R) / E(A) is a weighted mean of R and lies within mean(R) +/- cap*SD(R).
        def bounds(z):return max(min(z),z.mean()-cap*z.std()),min(max(z),z.mean()+cap*z.std())
        l,h=bounds(a)
        p,q=bounds(c)
        assert p>0
        w([label,len(a),len(c),cap,*np.round([a.mean(),c.mean(),f(a,c),l/q,h/p,min(om),max(om)],6)])

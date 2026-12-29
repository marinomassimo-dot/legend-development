"""Exploratory energy-budget intervention. Compare a fresh pulse with identical prior work."""
from summarize import *
def go():
    data=list(csv.DictReader(open(P/'recovery.tsv'),delimiter='\t'))
    rows=[]
    for r in data:
        if r['ion']!='K':continue
        s,i=int(r['block']),int(r['point'])
        row=design(s,6)[i]
        normal=[]
        for k in (2,3):
            off,trace=simulate(row,2,k,0,trace=True,no_charge=True)
            z=simulate(row,2,k,0,retest=10)
            assert np.allclose(z[:321],trace[:321],rtol=0,atol=2e-6)
            assert np.isclose(z[320,2]-row[1],float(r['ATP0_'+('pair' if k==3 else 'refill')]),atol=2e-6)
            # Absolute pre-bout state is left intact. Compare total deviation from original rest.
            n,w,a,p=z[-33:,:4].T
            assert np.isclose(z[-1,5],off[outputs.index('cost_requested')]*1.1,atol=.0001)
            normal.append([off[outputs.index('KRecoveryAbs')],off[outputs.index('NaRecoveryAbs')],np.trapezoid(abs(w-3),dx=.125),np.trapezoid(abs(n-row[0]),dx=.125),min(a),p[0],a[0],w[0],n[0]])
        c,b=np.array(normal)
        rows.append([s,i,int(r['worse']),float(r['change_total']),*(b-c),int(b[2]>1.01*c[2]),int(b[3]>1.01*c[3]),int(b[4]<c[4])])
    save(P,'recharge','block point post_K_worse K_delta dK_without_recharge dNa_without_recharge dK_bout11 dNa_bout11 dATP_min11 dPCr0 dATP0 dK0 dNa0 worseK11 worseNa11 lowerATP11',rows)
    a=np.array(rows)
    for x in (a,a[a[:,2]==1]):
        print(len(x),sum(x[:,4]<x[:,3]),sum(x[:,4]<=0),x[:,-3:].sum(axis=0),np.median(x,axis=0).round(5))
if __name__=='__main__':go()

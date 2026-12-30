"""Small-signal challenge with actual fit amplitudes. Keep whole specimen prefixes out."""
from collections import defaultdict
import sys
import numpy as np
from synphys import write
from transfer import read


def metrics(a):
    # equal prefixes, with a vector of pre and returning estimates per prefix
    x,y=a[:,0,:],a[:,1,:]
    den=x.sum(0)-x
    if np.min(den)<=0:
        return None
    own=(y.sum(0)-y)/den
    first=x*own[:,0,None]
    separate=x*own
    z=(y-first)[:,1:].mean(1)
    mae=lambda q: float(abs(y[:,1:]-q[:,1:]).mean())
    return float(z.mean()),int(sum(z>0)),mae(first),mae(x),mae(separate),float((y[:,3]-first[:,3]).mean())


def main(path):
    x,i,g,_,_,stable=read(path)
    p=i[:,0].astype(int)
    t=i[:,10].astype(int)
    freq=i[:,14].astype(int)
    voltage=[];rows=[];positions=[];precision=[]
    for family in ('coarse','patch'):
        good=(i[:,7]==family)&(freq==50)&stable
        for match in (125,250,500,1000,2000):
            if family=='patch' and match!=250: continue
            for gap in ((match,4000) if family=='coarse' else (match,)):
                ids=defaultdict(list)
                for k in np.unique(p[good]):
                    if family=='coarse' and min(sum(good&(p==k)&(t==u)) for u in (match,4000))<3:continue
                    ii=np.where(good&(p==k)&(t==gap))[0]
                    if len(ii)>=3:ids[i[ii[0],3]].append(ii)
                if len(ids)<4:continue
                ii=[k for v in ids.values() for k in v]
                head=[family,match,gap,len(ids),len(ii),sum(map(len,ii))]
                if family=='coarse' and match==250:
                    assert head[3:]==[22,41,225 if gap==250 else 200]
                if family=='patch':assert head[3:]==[8,9,59]
                a=g['base']
                for ix in ii:assert np.allclose(a[ix],a[ix,:1],equal_nan=True)
                for m in (1,2):
                    spans=[]
                    for ix in ii:
                        r=np.sort(a[ix,0][np.isfinite(a[ix,0])])
                        if len(r)>=2*m:spans.append(r[-m]-r[m-1])
                    if spans:
                        voltage.append(head+[m,len(spans),float(np.median(spans)),float(max(spans)),
                                       *[int(sum(np.array(spans)>=d)) for d in (1,2,5,10,20)]])
                for name,r in [('primary',g['response']),('ordinary',g['fit']),('corrected',g['response']-g['noise'])]:
                    obs=np.array([np.mean([r[h].mean(0) for h in kk],axis=0) for kk in ids.values()])
                    obs=obs[:,[0,1,2,3,8,9,10,11]].reshape(len(ids),2,4)
                    ok=np.isfinite(obs).all((1,2))
                    obs=obs[ok]
                    if len(obs)<4:continue
                    m=metrics(obs)
                    if m is None:continue
                    loo=[metrics(np.delete(obs,j,0)) for j in range(len(obs))]
                    e=[z[0] for z in loo if z is not None]
                    rows.append(head+[name,len(obs),*m,len(e),min(e) if e else 'NA',max(e) if e else 'NA'])
                    if match!=250:continue
                    x0,y=obs.mean(0)
                    vh=-53.2; e0=-67.013877; e1=-62.375231
                    for j in range(4):
                        s=y[j]/x0[j]
                        ec=vh+s*(e0-vh)
                        positions.append(head+[name,j+1,x0[j],y[j],s,ec,(ec-e0),s*(vh-e0)/(vh-e1),y[j]-x0[j]*y[0]/x0[0]])
                    if family=='coarse' and gap==250:
                        for dv in (1,2,5,10,20,22.8):
                            # Conditional projections using the same fitted first response at vh.
                            adjusted=vh+y[0]/x0[0]*(e0-vh)
                            out=[y[0]*(e-vh+dv)/(vh-e) for e in (e0,adjusted,e1)]
                            precision.append([name,dv,*out,abs(out[0]-out[1]),abs(out[1]-out[2])])
    tags='family short_ms gap prefixes pairs sweeps '
    write('scaling_voltage',tags+'per_tail supported median_span max_span ge1 ge2 ge5 ge10 ge20',voltage)
    write('scaling_test',tags+'measure used residual positive mae_common mae_same mae_position last_residual omissions low high',rows)
    write('scaling_positions',tags+'measure position early return scale implied_E delta_E gain_fixed_shift residual',positions)
    write('scaling_precision','measure voltage_step conductance reversal mixed separation_AB separation_BC',precision)


if __name__=='__main__':main(sys.argv[1])

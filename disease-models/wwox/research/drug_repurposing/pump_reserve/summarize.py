"""Aggregate design stress tests, never a success probability. Read scratch arrays only."""
from dynamics import *
import csv
ix={k:i for i,k in enumerate(outputs)}
def value(a,k):return a[...,ix[k]]
def usable(a):
    assert np.isfinite(a).all()
    return ((value(a,'minNa')>=3)&(value(a,'maxNa')<=40)&(value(a,'minK')>=1)&(value(a,'maxK')<=16)&
            (value(a,'nadir')>=.15)&(value(a,'balance')<=1e-4)&(abs(value(a,'cost')-value(a,'cost_requested'))<=1e-4))
def read(t,law,blocks,short=False):
    bundle=[];params=[]
    for s in range(blocks):
        inp=np.load(t/('dyn'+str(law)+'_'+str(s)+'.npz'))
        assert list(inp['cols'])==outputs
        prm=inp['params']
        assert np.allclose(prm,design(s,10 if law==0 else 7))
        n=128 if short else len(prm)
        params.append(prm[:n]);bundle.append(inp['z'][:n])
    z=np.concatenate(bundle)
    assert np.isfinite(z).all()
    return z,np.concatenate(params)
def save(t,name,fields,rows):
    with (t/(name+'.tsv')).open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow(fields.split())
        for row in rows:
            assert len(row)==len(fields.split()),(row,fields)
            w.writerow([round(float(v),6) if isinstance(v,(float,np.floating)) else v for v in row])
def med(a,m):return np.median(a[m]) if m.any() else np.nan
def fold(b,a):
    return np.divide(b,a,out=np.full_like(b,np.nan),where=a>0.)
def predicate(x,y,cut=.10,floor=.1,pair=('n10','k10')):
    nx,kx=(value(x,k) for k in pair)
    ny,ky=(value(y,k) for k in pair)
    valid=(nx>=floor)&(kx>=floor)
    hits=((ny<=(1-cut)*nx)&(ky<=(1-cut)*kx)&(value(y,'nadir')>=value(x,'nadir')-1e-5))
    return valid,hits
def run(t,blocks=8,full=True,out=P):
    comparisons=[];mask_rows=[];energy=[];convergence=[];rival=[];overlay=[]
    for law in ([0,1,2] if full else [0]):
        zz,param=read(t,law,blocks)
        allvalid=usable(zz)
        print('law',law,'runs',allvalid.size,'survive',allvalid.sum(),'max balance error',np.max(value(zz,'balance')),flush=True)
        for mi,label in enumerate(['Na','K']):
            this=zz[:,mi];ok=allvalid[:,mi]
            for li,lesion in enumerate(losses):
                a=this[:,li]
                x,store,refill,pair=a.transpose(1,0,2)
                eligible=ok[:,li].all(axis=1)
                mask_rows.append([law,label,lesion,len(x),*ok[:,li].sum(axis=0),eligible.sum(),((value(a,'nadir')<.15).any(axis=1)).sum(),((value(a,'maxK')>16).any(axis=1)).sum()])
                # Equal-work diagnostic for the false inference from ATP compared with intact pumps.
                intact=this[:,0,0]
                keep=ok[:,li,0]&ok[:,0,0]&(value(intact,'n10')>=.10)&(value(intact,'k10')>=.10)
                higher=(value(x,'nadir')>value(intact,'nadir')+.001)
                worse=(value(x,'n10')>1.10*value(intact,'n10'))&(value(x,'k10')>1.10*value(intact,'k10'))
                rival.append([law,label,lesion,keep.sum(),sum(keep&higher),sum(keep&worse),sum(keep&worse&higher),med(value(x,'nadir')-value(intact,'nadir'),keep),med(value(x,'excess_pump')-value(intact,'excess_pump'),keep)])
                for ai,action in enumerate(arms):
                    y=a[:,ai]
                    energy.append([law,label,lesion,action,eligible.sum(),*[med(value(y,k),eligible) for k in outputs]])
                for compare,old,new in [('store',x,store),('refill',x,refill),('pair',x,pair),('add_store',refill,pair),('add_refill',store,pair)]:
                    valid,hit=predicate(old,new)
                    m=eligible&valid
                    if law==0:
                        for b in range(blocks):
                            k=m&(np.arange(len(m))//1024==b)
                            convergence.append([label,lesion,compare,b,k.sum(),sum(k&hit),np.mean(hit[k]) if np.any(k) else np.nan])
                    comparisons.append([law,label,lesion,compare,m.sum(),sum(m&hit),*[med(1-fold(value(new,k),value(old,k)),m) for k in ['n10','k10']],
                                      *[med(value(new,k)-value(old,k),m) for k in ['first_min','nadir','p_end','excess_pump','NaRecoveryAbs','KRecoveryAbs']],
                                      sum(m&(value(new,'first_min')>value(old,'first_min')+.01)&~hit)])
                    for what,floor,cols in [('early',.1,('n1','k1')),('primary',.1,('n10','k10')),('tiny',1e-6,('n10','k10')),('absolute',.1,('NaLateAbs','KLateAbs')),('post',.1,('NaRecoveryAbs','KRecoveryAbs'))]:
                        for cut in (.05,.10,.20):
                            vk,hh=predicate(old,new,cut,floor,cols)
                            overlay.append([law,label,lesion,compare,what,cut,sum(eligible&vk),sum(eligible&vk&hh)])
                for cut in (.05,.10,.20):
                    vs,hs=predicate(store,pair,cut)
                    vr,hr=predicate(refill,pair,cut)
                    overlay.append([law,label,lesion,'both_singles','primary',cut,sum(eligible&vs&vr),sum(eligible&vs&vr&hs&hr)])
    save(out,'effects','law demand lesion comparison eligible pass median_Na_drop median_K_drop delta_first_min delta_nadir delta_p_end delta_J delta_Na45_AUC delta_K45_AUC first_gain_without_joint',comparisons)
    save(out,'curves','law demand lesion arm usable '+' '.join(outputs),energy)
    save(out,'stress','law demand lesion comparison metric cut eligible pass',overlay)
    save(out,'coverage','law demand lesion n base store refill pair complete depleted high_K',mask_rows)
    save(out,'trap','law demand lesion n ATP_higher ions_worse misleading d_nadir d_extra_pump',rival)
    save(out,'precision','demand lesion comparison block n pass fraction',convergence)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 8,len(sys.argv)<3,Path(sys.argv[1]) if len(sys.argv)>2 else P)

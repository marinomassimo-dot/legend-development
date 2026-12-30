"""Descriptive cross-gene stress test. Selection, covariate support and repeated designs are explicit."""
from mouse_data import *
from features import pan
from itertools import combinations
def score(t,c,k):
    return t[:,k].mean(axis=1)-t[:,c].mean(axis=1)
def extend(t):
    return np.sqrt(t/t.sum(axis=1,keepdims=True))
def choose(x,c,k):
    single=[(c,k)]+[([j for j in c if i!=j],[j for j in k if i!=j]) for i in c+k]
    all_ix=[(list(idx),sorted(set(c+k)-set(idx)))for idx in combinations(sorted(c+k),len(c))]
    assert (c,k) in all_ix
    return np.array([score(x,*pair)for pair in single+all_ix]).T,len(single)
def fp(x):return None if x is None or not np.isfinite(x) else float(x)
def main(cache):
 a=np.load(cache/'rna.npz')
 g=list(map(str,a['genes']));names=list(a['sample'])
 x=a['tpm'];dev=a['dev'];t=a['types'];d={z:i for i,z in enumerate(g)}
 covered=np.isfinite(t).all(1)&np.isfinite(dev).all(1)&(dev.min(1)>0)&(t.sum(1)>0)
 exclude=np.isin(g,glist)
 res=[];absval=[];matches=[];balance=[];cross=[];univ=[];persample=[]
 for model,(s0,s1) in models.items():
    c,k=[[i for i,n in enumerate(names)if n.startswith(p)]for p in (s0,s1)]
    assert len(c)>1 and len(k)>1 and not (set(c)&set(k))
    target={z:x[d[z]] for z in glist if z in d}
    for l,group in pan.items():
        if len(group)>1 and l!='other' and set(group)<=target.keys():target['set_'+l]=sum(target[z]for z in group)
    for z,b in target.items():
        persample.extend([model,names[i],z,b[i]]for i in c+k)
        for tag in ['TPM','neuron','vesicle','inhibition','glia','V0','V1partners']:
            den=np.ones_like(b) if tag=='TPM' else target['set_'+tag]
            if np.min(den[c+k])<=0:continue
            val=b/den
            effect=None;lo=None;hi=None
            if np.min(val[c+k])>0:
                v=np.log2(val).reshape(1,-1)
                f,n=choose(v,c,k);u=2**f[0,:n];effect=u[0];lo=min(u[1:]);hi=max(u[1:])
            ratio=np.mean(val[k])/np.mean(val[c]) if np.mean(val[c])>0 else None
            absval.append([model,z,tag,len(c),len(k),val[c].mean(),val[k].mean(),ratio,effect,lo,hi])
    good=x[:,c+k].min(1)>0
    q=np.zeros_like(x);np.log2(x,out=q,where=x>0)
    fc,n=choose(q,c,k)
    for mode in ('abundance','cell_age','base_age'):
        informed=mode!='abundance'
        ok=good&(~exclude)
        if informed:ok=ok&covered
        inds=np.flatnonzero(ok)
        univ.append((model,mode,len(g),int(good.sum()),int((good&covered).sum()),len(inds)))
        ix0=c if mode=='base_age' else c+k
        ax=q[:,ix0].mean(1)
        if informed:
            cell=extend(t[inds])
            sl=np.diff(np.log2(dev[inds]),axis=1)
        for gene in sorted(glist):
            if gene not in d:continue
            j=d[gene]
            if not good[j] or (informed and not covered[j]):continue
            ab=np.abs(ax[inds]-ax[j])
            typegap=np.linalg.norm(cell-extend(t[[j]]),axis=1)if informed else np.zeros(len(ab))
            slopegap=np.linalg.norm(sl-np.diff(np.log2(dev[j])),axis=1) if informed else np.zeros(len(ab))
            distance=np.sqrt(ab**2+(4*typegap)**2+slopegap**2)
            ordidx=np.argsort(distance,kind='stable')
            for size in (10,30,100):
                pick=ordidx[:size];ref=inds[pick]
                gap=fc[j]-np.median(fc[ref],axis=0)
                valid=gap[n:];v=gap[:n]
                rank=(fc[ref,0]<fc[j,0]).mean()
                p=sum(np.abs(valid)>=abs(v[0])-1e-10)
                res.append([model,mode,gene,size,2**fc[j,0],2**np.median(fc[ref,0]),2**v[0],rank,2**min(v[1:]),2**max(v[1:]),p,len(valid),max(distance[pick]),max(ab[pick]),max(typegap[pick]),max(slopegap[pick])])
                if size==30 and mode=='cell_age':
                    matches.extend([model,gene,a0+1,g[inds[jj]],distance[jj],ab[jj],typegap[jj],slopegap[jj],2**fc[inds[jj],0]]for a0,jj in enumerate(pick))
    print(model,len(c),len(k),len(matches),flush=True)
 write('coding_sample','group library feature value',persample)
 write('tissue_folds','group gene ref n_ctrl n_ko ctrl_mean ko_mean arithmetic_fold geom_fold omit_low omit_high',absval)
 write('gene_match','group mode gene n fold median_ref_fold relative_fraction fraction_below loo_low loo_high as_extreme_or_more label_splits max_distance max_log_ab_gap max_cell_gap max_slope_gap',res)
 write('neighbors','group target rank reference distance log_ab_gap cell_gap slope_gap fold',matches)
 write('eligible','group mode coding all_positive also_external comparator_n',univ)
 for z in glist:
    cand=[x for x in res if x[0]in ('Syn_H','Syn_C') and x[1]=='cell_age' and x[2]==z and x[3]==30]
    if len(cand)!=2:continue
    down=all(y[7]<=.2 and y[9]<1 for y in cand);up=all(y[7]>=.8 and y[8]>1 for y in cand)
    if down or up:cross.append([z,'lower' if down else 'higher',*[v for y in cand for v in (y[4],y[6],y[7],y[12])]])
 write('cross_tissue','gene direction H_raw H_relative H_fraction H_maxD C_raw C_relative C_fraction C_maxD',cross)
if __name__=='__main__':main(Path(sys.argv[1]))

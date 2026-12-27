"""Public postnatal mosaic. Within-group and leave-class-out sensitivity.
Use cycle66 inputs. Compare Wwox with other perturbations on similar support.
"""
import numpy as np
from pathlib import Path
import sys,json,gzip
from pv_transfer import save
from resolution import feature_columns
from mosaic import animals
cache,out=map(Path,sys.argv[1:])
manifest=Path(__file__).with_name('cycle66.sha256')
genes=[l.split()[1][:-4] for l in manifest.read_text().splitlines()]
fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
def meta(k):
    return np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
def names(k):return [s for s,n in fields[k]['valCounts']]
tag=meta('gene_target')
target=names('gene_target')
assert target[2:4]==['Non_target','Safe_target']
keep=(meta('neuron_type')==names('neuron_type').index('GABA'))&(meta('region_level2')==names('region_level2').index('Isocortex'))&(tag>=2)
a=tag[keep]
keys={k:meta(k)[keep] for k in ['source','batch','predicted_group','predicted_subclass']}
subnames=names('predicted_subclass')
sc=np.array([int(n.split()[0]) if n.split()[0].isdigit() else -1 for n in subnames])[keys['predicted_subclass']]
assert 'Pvalb chandelier' in next(n for n in subnames if n.startswith('051 '))
d=meta('numRNAUMIs')[keep].astype(float)
labels,mat=feature_columns(cache,keep,d,genes,manifest.name)
assert labels==genes
info=animals(cache/'media-3.xlsx')
lit=np.array([info[name][0] for name in names('source')])[keys['source']]
g=['Slc16a7','Mpc1','Mpc2','Slc25a12']
x=mat[:,[genes.index(i) for i in g]]
x=np.column_stack([x*1e6/d[:,None],x,x>0])
key=np.unique(np.column_stack(list(keys.values())),axis=0,return_inverse=True)[1].ravel()
ww=target.index('Wwox')
def evaluate(sel,n,other=False):
    # Refit pooled depth quantiles for each perturbation and matched comparison.
    ids=np.flatnonzero(sel)
    idx=ids[np.argsort(a[ids],kind='stable')]
    arms=np.split(idx,np.cumsum(np.bincount(a[idx],minlength=len(target)))[:-1])
    ctr=np.r_[arms[2],arms[3]]
    if not len(arms[ww]) or not len(arms[2]) or not len(arms[3]):return
    state={}
    for label in [ww]+([i for i in range(4,len(target)) if i!=ww] if other else []):
        z=arms[label]
        if len(z)==0:continue
        cuts=np.quantile(d[np.r_[z,ctr]],np.arange(1,n)/n)
        token=tuple(np.floor(cuts))
        def groups(ids):
            b=key[ids]*n+np.searchsorted(cuts,d[ids])
            u,k,f=np.unique(b,return_inverse=True,return_counts=True)
            k=k.ravel()
            y=np.zeros((len(f),x.shape[1]))
            np.add.at(y,k,x[ids])
            return u,k,f,y/f[:,None]
        if token not in state:
            if len(state)>8:state.clear()
            state[token]=[groups(arm) for arm in arms[2:4]]
        u,k,f,y=groups(z)
        w=f.copy()
        aligned=[y]
        for c,_,size,v in state[token]:
            p=np.minimum(np.searchsorted(c,u),len(c)-1)
            w=np.minimum(w,np.where(c[p]==u,size[p],0))
            aligned.append(v[p])
        if not w.sum():continue
        effective=z[w[k]>0]
        armsums=(np.array(aligned)*w[None,:,None]).sum(1)
        ratio=np.divide(armsums[0],armsums[1:].mean(0),out=np.full(x.shape[1],np.nan),where=armsums[1:].sum(0)>0)
        yield label,w.sum(),len(set(lit[effective])),len(set(keys['source'][effective])),ratio,armsums
slices={'Pvalb052':sc==52,'Chandelier051':sc==51,'Pvalb_both':np.isin(sc,[51,52]),'rest66':sc!=52,'rest_excl_both':~np.isin(sc,[51,52])}
outside=slices['rest_excl_both']
for i in np.unique(sc[(a==ww)&outside]):
    slices['only_%03d'%i]=sc==i
    slices['omit_%03d'%i]=(sc!=i)&outside
rows=[]
background=[]
for name,sel in slices.items():
    for bins in [3,5,10]:
        screen=bins==5 and name in ('Pvalb052','rest66','rest_excl_both')
        stats=list(evaluate(sel,bins,screen))
        if not stats or stats[0][0]!=ww:
            rows.append([name,bins,0,0,0]+['NA']*18)
            continue
        _,size,fam,mice,r,s=stats[0]
        rows.append([name,bins,size,fam,mice,*r,*s[0,4:6],*(s[0,:2]/s[1,:2]),*(s[0,:2]/s[2,:2])])
        if screen:
            for scale,offset in [('cell',0),('count',4),('detected',8)]:
                for width in [.25,.5]:
                    def valid(y):return all(np.isfinite(y[offset:offset+2])) and min(y[offset:offset+2])>0
                    eligible=[y[offset:offset+2] for j,b,l,m,y,v in stats[1:] if abs(b-size)<=size*width and valid(y)]
                    if not eligible:continue
                    y=np.array(eligible)
                    hi=y[:,0]>=r[offset]
                    lo=y[:,1]<=r[offset+1]
                    background.append([name,scale,width,size,*r[offset:offset+2],len(y),hi.sum(),lo.sum(),(hi&lo).sum(),np.sum(y[:,0]/y[:,1]>=r[offset]/r[offset+1])])
save(out/'cycle67_classes.tsv','class bins support litters mice Slc16a7 Mpc1 Mpc2 Slc25a12 Slc16a7_count Mpc1_count Mpc2_count Slc25a12_count Slc16a7_detect Mpc1_detect Mpc2_detect Slc25a12_detect Slc16a7_weighted_UMI Mpc1_weighted_UMI Slc16a7_NT Mpc1_NT Slc16a7_safe Mpc1_safe',rows)
save(out/'cycle67_background.tsv','class scale relative_width support Slc16a7 Mpc1 eligible at_least_Slc16a7 at_most_Mpc1 both ratio_at_least',background)

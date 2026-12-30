"""Empirical comparators across perturbations, extending the PV comparison to cortex and hippocampus.
Reuses existing public, hash-checked processed vectors. Different classes in same mice overlap.
"""
from empirical import *
from shaft import genes
from cells import json,gzip,zlib,animals
from itertools import combinations
pump=[x.capitalize()for x in genes]
other='Gss Gclc Gclm Gpx1 Gsr Txnrd1 G6pdx Pgd Prdx2 Slc25a39 Syp Wwox'.split()
class Panel(Whole):
 def __init__(self,p,cache,site):
    src={r['name']:r['sha256']for r in tsv('perturb_inputs.tsv')}
    def target(k):
        loc=p/k
        if not loc.exists():loc=cache/'mosaic'/k
        assert sha(loc)==src[k]
        return loc
    m=json.loads(target('dataset.json').read_text())
    info={i['name']:i for i in m['metaFields']}
    def vec(k):
        x=np.frombuffer(gzip.decompress(target(k+'.gz').read_bytes()),info[k]['arrType'].lower())
        assert len(x)==m['sampleCount'];return x
    def labels(k):return [a for a,n in info[k]['valCounts']]
    self.names=labels('gene_target');self.n=len(self.names);self.g=self.names.index('Wwox')
    assert self.names[2:4]==['Non_target','Safe_target']
    reg=animals(target('media-3.xlsx'))
    tag=vec('gene_target')
    tp='Glut' if site.endswith('_E') else 'GABA'
    brain='HIP' if site.startswith('hip') else 'Isocortex'
    keep=(tag>=2)&(vec('region_level2')==labels('region_level2').index(brain))&(vec('neuron_type')==labels('neuron_type').index(tp))
    if site=='PV':keep&=vec('predicted_subclass')==labels('predicted_subclass').index('052 Pvalb Gaba')
    self.tag=tag[keep];self.pv=len(self.tag);self.idx=np.isin(self.tag,[2,3,self.g])
    self.dep=vec('numRNAUMIs')[keep].astype(float)
    self.cat=np.column_stack([vec(k)[keep]for k in ('source','batch','predicted_group','predicted_subclass')])
    self.lit=np.array([reg[s][0]for s in labels('source')])[self.cat[:,0]]
    self.age=np.array([reg[s][2]for s in labels('source')])[self.cat[:,0]]
    self.genes=pump+other
    self.y=np.empty((self.pv,len(self.genes)))
    for i,g in enumerate(self.genes):
        b=zlib.decompress(target(g+'.bin').read_bytes())
        pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==g
        raw=np.frombuffer(b,dtype='<f4',offset=pos)
        assert raw.shape==tag.shape
        v=np.expm1(raw[keep].astype(float))*self.dep/10000
        assert v.min()>=0 and np.abs(v-np.rint(v)).max()<.001
        self.y[:,i]=np.rint(v)*1e6/self.dep
def run(p,cache):
    out=[];comp=[];allsets=[];support=[]
    original=load('shaft_cells.tsv','subset depth state method feature')
    for site in ('PV','hip_E','cortex_I','cortex_E'):
        a=Panel(p,cache,site)
        print(site,len(a.tag),a.n,flush=True)
        for basis,bins in [('three',5),('all',5),('all',1),('all',10)]:
            for method,info,v in a.estimate(bins,False,basis,0):
                g=a.g;spec=[site,basis,bins,method]
                print(*spec,flush=True)
                pre=(info[:,2]>=.75*info[g,2])&(info[:,2]<=1.25*info[g,2])&(np.abs(info[:,3]-info[g,3])<=7)&(np.abs(info[:,4]-info[g,4])<=1)
                pre[g]=False
                good=pre&(v[:,:,:len(pump)].min(axis=(1,2))>0)
                support.append([*spec,len(a.tag),*info[g],sum(pre),sum(good)])
                folds=ratio(v[:,0:1],v[:,1:])
                z=ratio(v[:,0],v[:,1:].mean(1))
                f=pump.index('Atp6v1f');d=pump.index('Atp6v1d')
                if basis=='three':
                    prior=original[site,'5','0',method,'Atp6v1f_Atp6v1d']
                    assert np.allclose(folds[g,:,f]/folds[g,:,d],[float(prior[x])for x in ('W_over_NT','W_over_ST')])
                def metrics(label,x):
                    valid=good&np.isfinite(x)
                    out.append([*spec,label,x[g],sum(valid),sum(x[valid]<=x[g]),sum(x[valid]>=x[g]),np.median(x[valid])])
                for i,k in enumerate(a.genes):metrics(k,z[:,i])
                fd=ratio(z[:,f],z[:,d])
                metrics('F_D',fd)
                y=z[:,:len(pump)]
                ok=good.copy();ok[g]=True
                dif=np.abs(np.log2(fd[g]))
                log=np.log2(y[ok]);amplitudes=np.ptp(log,axis=1)
                comp.append([*spec,fd[g],sum(good),sum(np.abs(np.log2(fd[good]))>=dif),sum(amplitudes>=dif-1e-10)-1,
                       sum(abs(np.log2(y[g,i]/y[g,j]))>=dif-1e-10 for i,j in combinations(range(len(pump)),2))])
                if basis=='all' and bins==5 and method=='mass':
                    for j in np.flatnonzero(ok):
                        allsets.append([site,a.names[j],*info[j,2:],*z[j],fd[j]])
    write('shaft_background','site bands depth method all_profiles W_before W_matched weight mice litters other_support other_complete',support)
    write('shaft_comparators','site bands depth method feature W_ratio n at_or_below at_or_above median',out)
    write('shaft_search','site bands depth method F_over_D n others_FD_as_extreme others_any_as_extreme W_pairs_as_extreme_of45',comp)
    write('shaft_by_perturbation','site perturbation mass mice litters '+' '.join(a.genes)+' F_over_D',allsets)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))

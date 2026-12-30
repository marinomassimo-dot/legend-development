"""Count and capture sensitivity in the two neuronal classes. No additional biological samples."""
from route import *
from orthogonal import get
import gzip,json,itertools
def metadata(d):
    f={v['name']:v for v in json.loads((d/'dataset.json').read_text())['metaFields']}
    def array(k):
        a=np.frombuffer(gzip.decompress((d/(k+'.gz')).read_bytes()),f[k]['arrType'].lower())
        assert len(a)==6348631
        return a
    def mask(k,tags):
        names=[s for s,n in f[k]['valCounts']]
        return np.isin(array(k),[names.index(t) for t in tags])
    z=mask('region_level2',['HIP','Isocortex'])&mask('neuron_type',['Glut','GABA'])&(array('gene_target')>=2)
    for k,h in [('num_guides','882f8a63037998a6a60f5e395e80cad388d16277e15394bc6c5daa5de8f72800'),('guideUMIs','b87b57d26bb0508bff9237af4c4bad50e25e638273f81de39fc85e28fd938c7d')]:
        p=get(d,k+'.gz','metaFields/'+k+'.bin.gz')
        assert hashlib.sha256(p.read_bytes()).hexdigest()==h
    return array('gene_target')[z],array('num_guides')[z],array('guideUMIs')[z]
def compute(d,out):
    prepare(d)
    args=data(d)
    group,lookup,cat,lit,u,tx,regs=args
    g,ng,gu=metadata(d)
    assert np.array_equal(group,g) and np.isfinite(ng).all() and np.isfinite(gu).all()
    sel=np.isin(group,[2,3,lookup.index('Wwox')])
    names=['Slc38a1','Slc38a2','Slc4a8','Slc4a10','Wwox']
    source=tx[:,[panel.index(k) for k in names]]
    extended=np.column_stack([source,(source>0)*u[:,None]/1e6])
    targets[:]=names+[k+'+' for k in names]
    rows=[];checks=[]
    for one,depth in [(0,1),(1,1),(1,2),(1,5)]:
        arms=[]
        for key in ['CTX_PV','CTX_Glut']:
            incl=regs[key]&sel&((ng==1) if one else True)
            ref=gu[incl&(group<4)]
            cut=np.quantile(ref,np.arange(1,depth)/depth)
            strata=np.column_stack([cat,np.searchsorted(cut,gu)])
            arms.append(source_means((group,lookup,strata,lit,u,extended,regs),incl,5,targets))
        common=sorted(arms[0].keys()&arms[1].keys())
        ll=np.array([arms[0][j][0] for j in common])
        litter=np.unique(ll)
        if len(litter)<3:raise ValueError('too few litters')
        for area,arm in zip(['CTX_PV','CTX_Glut'],arms):
            count=sum(arm[j][1] for j in common)
            y=np.stack([arm[j][2] for j in common])
            avg=y.mean(0)
            for i,name in enumerate(names):
                c=avg[:,i]
                det=avg[:,i+len(names)]
                mr=c[0]/c[1:].mean()
                dr=det[0]/det[1:].mean()
                rows.append([area,one,depth,len(ll),len(litter),count,name,c[0],c[1:].mean(),*det,mr,dr,mr/dr])
            # Folds of regional means, no individual ratios required for sign counts.
            def compare(v):
                fc=v[0,:2]/v[1:,:2].mean(0)
                return [*fc,fc[0]/fc[1]]
            all_fc=compare(avg)
            ind=y[:,0,:2]-y[:,1:,:2].mean(1)
            byd=np.array([ind[ll==q].mean(0) for q in litter])
            skip=np.array([compare(y[~np.isin(ll,p)].mean(0)) for p in itertools.combinations(litter,2)])
            def agree(z):return [(z[:,0]>0).sum(),(z[:,1]<0).sum(),((z[:,0]>0)&(z[:,1]<0)).sum()]
            checks.append([area,one,depth,len(ll),len(litter),count,*all_fc,*agree(ind),*agree(byd),len(skip),((skip[:,0]>1)&(skip[:,1]<1)).sum(),*skip.min(0),*skip.max(0)])
    tab(out/'guide_terms.tsv','region one guide_bins mice litters weight gene mean_W mean_ref detection_W detection_N detection_S RNA_fold detection_fold positive_fold',rows)
    tab(out/'guide_check.tsv','region one guide_bins mice litters weight A1 A2 balance mice_up mice_down mice_both litter_up litter_down litter_both omissions retained low1 low2 lowbalance high1 high2 highbalance',checks)
if __name__=='__main__':compute(*map(Path,sys.argv[1:]))

"""Public UCSC mosaic. Exact balance as in opposed.py. Run CACHE OUT.
Optionally pass mos.npz prepared with screen360.data(CACHE) as third argument."""
from screen360 import data,Path,np,csv,sys
from bands363 import zlib,hashlib,gzip,json,get
from interaction249 import dump
from collections import defaultdict

GENES='Wwox Abcc8 Trpm4 Kcnj11 Kcnq5 Kcnj8 Abcc9 Kcnb1'.split()
def load(cache,orig=None):
    d=data(orig or cache)
    idx=json.loads((cache/'index.json').read_text())
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    def read(k):
        return np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
    def mask(k,tags):
        names=[z[0]for z in fields[k]['valCounts']]
        return np.isin(read(k),[names.index(s)for s in tags])
    use=mask('gene_target',['Wwox','Non_target','Safe_target'])&mask('region_level2',['Isocortex','HIP','TH'])
    assert np.array_equal(read('numRNAUMIs')[use],d['depth'])
    p=cache/'Trpm4.bin'
    if not p.exists():get(cache,p.name,'exprMatrix.bin',idx['Trpm4'])
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='6d4c5fc6cacab39e1eeec0a706f97569c3d47d39e294356cf3947843f22875b5'
    b=zlib.decompress(p.read_bytes())
    pos=2+int.from_bytes(b[:2],'little')
    assert b[2:pos].decode()=='Trpm4'
    z=np.expm1(np.frombuffer(b,'<f4',offset=pos)[use].astype(float))*d['depth']/10000
    assert np.abs(z-z.round()).max()<0.001
    d['raw']=np.column_stack([d['raw'],z.round()])
    d['genes']=list(d['genes'])+['Trpm4']
    return d

def grouping(d,mask,bins):
    a=d['arm'];b=d['depth']
    ix=np.flatnonzero(mask)
    q=np.searchsorted(np.quantile(b[ix],np.arange(1,bins)/bins),b[ix])
    _,m=np.unique(np.column_stack([d['cat'][ix],q]),axis=0,return_inverse=True)
    by=defaultdict(lambda:[[],[],[]])
    for h,k in zip(m.ravel(),ix):by[h][a[k]].append(k)
    return [[np.array(r)for r in v]for v in by.values()if all(len(z)>0 for z in v)]

def main(cache,out,orig=None):
    d=load(cache,orig)
    genes=d['genes']
    x=d['raw'][:,[genes.index(g)for g in GENES]]
    y=x*1e6/d['depth'][:,None]
    table=[];pairs=[]
    for name,mask in [('hipE',d['hip']&d['exc']),('PV',d['ctx']&d['inh']&d['pv']),('ctxE',d['ctx']&d['exc']),('otherI',d['ctx']&d['inh']&~d['pv'])]:
        for bins in [5,3,10]:
            sets=grouping(d,mask,bins)
            lt=np.unique([d['litter'][t[0][0]]for t in sets])
            by=np.zeros((len(lt),3,len(GENES)))
            wt=0
            for z in sets:
                a=min(map(len,z));wt+=a
                by[list(lt).index(d['litter'][z[0][0]])]+=a*np.stack([y[i].mean(0)for i in z])
            val=np.concatenate([by.sum(0)[None],by.sum(0)[None]-by])
            v=val[0]/wt
            ix=np.concatenate([z[0]for z in sets])
            hdr=[name,bins,len(sets),wt,len(ix),len(np.unique(d['animal'][ix])),len(lt)]
            nums=[val[:,0,i]for i in range(len(GENES))]
            sh=[(g,j,None) for j,g in enumerate(GENES)]+[('Abcc8/Kcnj11',1,3),('Abcc8/Trpm4',1,2),('Trpm4/Kcnj11',2,3)]
            for g,j,k in sh:
                for arm,ctrl in enumerate([val[:,1],val[:,2],val[:,1:].mean(1)]):
                    with np.errstate(divide='ignore',invalid='ignore'):
                        r=nums[j]/ctrl[:,j]
                        if k:r=r*ctrl[:,k]/nums[k]
                    if k is None:details=[int(x[ix,j].sum()),int(sum(x[ix,j]>0)),v[0,j],ctrl[0,j]/wt]
                    else:details=[np.nan]*4
                    table.append([*hdr,g,['N','S','avg'][arm],*details,r[0],r[1:].min(),r[1:].max()])
            for arm in (0,1,2):
                for partner in [2,3]:
                    expect=obs=sur=part=total=informative=0
                    for z in sets:
                        group=z[arm]
                        a=x[group,1]>0
                        h=x[group,partner]>0
                        expect+=sum(a)*sum(h)/len(group)
                        informative+=int(0<sum(a)<len(group) and 0<sum(h)<len(group))
                        obs+=sum(a&h);total+=len(group);sur+=sum(a);part+=sum(h)
                    pairs.append([name,bins,['tag','N','S'][arm],GENES[partner],total,len(sets),informative,sur,part,obs,expect])
    dump(out/'subunit365.tsv','group bins strata weight tagged mice litters gene ref tag_UMI tag_detected cpm_tag cpm_ref ratio omit_min omit_max',table)
    dump(out/'presence365.tsv','group bins arm partner eligible strata variable abcc8_positive partner_positive both expected_fixed_margins',pairs)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))

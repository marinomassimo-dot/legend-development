"""Sharp ratio bounds for mixtures of arbitrary weights over the specified references."""
from pooltransfer import *
import hashlib,gzip
from gclreserve import contrasts
from downstream import READER

def apply(cache,out):
    d=rows(out/'pooltransfer_reference.tsv')
    names=['NNT','NADK2','SLC2A1','PGD']
    profiles={}
    for mode in ('line1_early_Hepa_vs_Thy1','line1_mid_Hepa_vs_Thy1','line1_later_Hepa_vs_Thy1'):
        for c in ('median_A','median_B'):
            sub={r['gene']:float(r[c]) for r in d if r['comparison']==mode}
            profiles[(mode,c)]={g:sub[RENAME.get(g,g)] for g in names}
    pools=[('six_medians',list(profiles.values()))]
    all_samples=[]
    for s in Path(nrfwindow.__file__).with_suffix('.sha256').read_text().splitlines():
        sha,name=s.split()
        if not name.startswith('GSM'):continue
        path=cache/name
        assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
        with gzip.open(path,'rt')as f:
            rd=csv.reader(f)
            next(rd)
            sample={u:float(t) for u,t in rd}
        rec={g:sample[RENAME.get(g,g)] for g in names}
        all_samples.append((name,rec))
    pools.extend([('line1_individual',[r for s,r in all_samples if '_2242-1_' in s]),('all_individual',[r for s,r in all_samples])])
    with READER.with_name('inputs.tsv').open() as f:
        record,=[x for x in csv.DictReader(f,delimiter='\t') if 'Salmon' in x['input']]
    path=Path(record['input'])
    assert hashlib.sha256(path.read_bytes()).hexdigest()==record['sha256']
    with gzip.open(path,'rt')as f:
        rd=csv.reader(f,delimiter='\t')
        assert next(rd)[1:]==['cko1','cko2','cko3','cko4','cwt1','cwt2']
        x={s[0]:np.array(s[1:],float) for s in rd}
    results=[]
    for a,b in [('NNT','NADK2'),('SLC2A1','NADK2'),('SLC2A1','PGD'),('NNT','PGD')]:
        u=x[a]/x[b]
        target,lo,hi,pairs=contrasts(u,np.arange(6)>=4)
        for group,refs in pools:
            t=np.array([r[a]/r[b] for r in refs])
            assert t.min()>0
            limit=t.max()/t.min()
            delete=[np.delete(t,i) for i in range(len(t))]
            bounds=[v.max()/v.min() for v in delete]
            results.append([a,b,target,lo,hi,float(u[:4].min()/u[4:].max()),group,len(t),t.min(),t.max(),limit,
                            min(bounds),max(bounds),target/limit])
    save(out/'pooltransfer_bound.tsv','numerator denominator target omit_min omit_max weakest_pair profile_set n low high max_mixture_fold delete_min delete_max target_over_max',results)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('cache',type=Path)
    p.add_argument('out',type=Path)
    a=p.parse_args()
    apply(a.cache,a.out)

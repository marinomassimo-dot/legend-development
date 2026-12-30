"""Reconcile marker-level and junction estimates. Requires all 18 validated counts.
No sequences or read names are written. No reads duplicated across genes in a panel."""
from pathlib import Path
import numpy as np,csv,hashlib,sys
from readcheck import src,targets
from compare_guides import writer
from itertools import combinations
runs=sorted(csv.DictReader(open(src/'PRJNA657175.tsv'),delimiter='\t'),key=lambda x:x['run_accession'])
ids=[r['run_accession'] for r in runs]
assert [r['sample_title'] for r in runs]==['Cerebral Organoids untreated '+str(i) for i in [1,2]]+['Cerebral Organoids KO/WWOX '+str(i) for i in [1,2,3,4]]
tots=np.array([int(r['read_count']) for r in runs])
def load(d,tag,manifest):
    results=[]
    for r in runs:
        file=d/(r['run_accession']+'.'+tag+'.counts')
        data={j[0]:j[1:] for j in csv.reader(file.open(),delimiter='\t')}
        assert data.pop('TOTAL')[:2]==[r['read_count'],r['base_count']]
        results.append(data)
        manifest.append(hashlib.sha256(file.read_bytes()).hexdigest()+'  '+file.name+'\n')
    keys=sorted(set.union(*(set(v) for v in results)))
    return {k:np.array([[int(v) for v in z.get(k,['0','0'])[:2]] for z in results]).T for k in keys}
def effect(x):
    if (x<=0).any():return ['NA']*5
    lv=np.log2(x)
    def contrast(k):return np.exp2(lv[k].mean()-lv[~k].mean())
    idx=np.arange(len(x))
    est=contrast(idx>=2)
    om=[np.exp2(lv[(idx!=j)&(idx>=2)].mean()-lv[(idx!=j)&(idx<2)].mean()) for j in idx]
    perm=[contrast(~np.isin(idx,L)) for L in combinations(idx,2)]
    return [*np.round([est,min(om),max(om)],6),sum(z<=est+1e-10 for z in perm),sum(z>=est-1e-10 for z in perm)]
def gm(v,L):
    z=np.asarray([v[g] for g in L.split()],dtype=float)
    assert np.all(z>0)
    return np.exp(np.mean(np.log(z),axis=0))
def run(d):
    manifest=[]
    labels=['accepted','cds','strict']
    data={h:load(d,h,manifest) for h in labels}
    p=Path(__file__).with_name('read.sha256')
    if p.exists():assert ''.join(manifest)==p.read_text()
    else:p.write_text(''.join(manifest))
    g=writer('reads','panel screen gene '+' '.join(ids)+' ratio omit_low omit_high order_low order_high')
    w=writer('reads_balance','panel screen numerator denominator min_read ratio omit_low omit_high order_low order_high')
    j=writer('reads_sites','junction screen '+' '.join(ids)+' ratio omit_low omit_high order_low order_high')
    k=writer('reads_choices','set screen left right min_read ratio omit_low omit_high order_low order_high')
    primary='ATP6V0B ATP6V1A ATP6V0A1 ATP6V1B2 ATP6V0D1 ATP6V0C DNM1 DNM2 DNM3 SLC32A1 GAD1 GAD2 SLC38A1 SLC38A2 NMNAT2 SH3GL2 SYNJ1 DNAJC6'.split()
    zero=np.zeros((2,6),int)
    for h in labels:
        L=data[h]
        for q,flag in enumerate(['all','Q20']):
            v={key:L.get(key,zero)[q] for key in sorted(targets.genes)}
            for gene,m in v.items():g([h,flag,gene,*m,*effect(m/tots)])
            sv='SYP SV2A VAMP2 SYN1'
            syn='SYN1 SNAP25 SYT1'
            house='ACTB HPRT1 TBP GUSB RPLP0 PPIA'
            a='ATP6V0A1 ATP6V0B ATP6V0D1'
            b='ATP6V1A ATP6V1B2 ATP6V1H'
            pump='ATP6V0A1 ATP6V1A ATP6V1B2 ATP6V0C'
            retrieval='DNM1 SYNJ1 SH3GL2 CLTC AP2M1'
            pairs=[(num,den) for num in primary+[a,b,pump,retrieval] for den in [sv,syn,house]]
            pairs+=[(a,b),('ATP6V0A1 ATP6V0D1',b),('ATP6V0B','ATP6V1A'),('ATP6V0B','DNM2'),('DNM2','DNM1'),(pump,retrieval),('GAD2','SLC32A1')]
            for num,den in pairs:
                low=min(v[t].min() for t in (num+' '+den).split())
                vals=effect(gm(v,num)/gm(v,den)) if low>0 else ['NA']*5
                w([h,flag,num,den,low,*vals])
            if h!='accepted':continue
            for key,arr in L.items():
                if ':' not in key or key.split(':')[0] not in primary:continue
                j([key,flag,*arr[q],*effect(arr[q]/tots)])
            # Pairs sharing exactly one splice endpoint, reported without transcript assignment.
            import collections
            pairs=collections.defaultdict(list)
            for key in L:
                if ':' not in key:continue
                gene,chrom,left,right,strand,*_=key.split(':')
                if gene not in primary:continue
                for end,site in zip('LR',[left,right]):pairs[gene,chrom,site,end].append(key)
            for design,Z in sorted(pairs.items()):
                for p0,p1 in combinations(sorted(Z),2):
                    u,r=L[p0][q],L[p1][q]
                    low=min(u.min(),r.min())
                    k([':'.join(design),flag,p0,p1,low,*(effect(u/r) if low>0 else ['NA']*5)])
if __name__=='__main__':run(Path(sys.argv[1]))

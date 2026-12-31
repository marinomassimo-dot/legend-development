"""Stress transfer of already seen sensor directions, no confirmatory inference."""
from supply import *
def animal(r):
    good={}; multi=defaultdict(set)
    with gzip.open(r/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz','rt') as f:
        for line in f:
            if '\ttranscript\t' not in line or 'transcript_biotype "protein_coding"' not in line or 'gene_name "' not in line or any(k in line for k in ('cds_start_NF','cds_end_NF')):continue
            k=dict(re.findall(r'(\w+) "([^"]+)"',line.split('\t')[-1]))
            g=k['gene_name'].upper()
            multi[g].add(k['gene_id'])
            good[k['transcript_id']+'.'+k['transcript_version']]=g
    groups={a['sample']:a['group']for a in read(root.parent/'vesicle_reacidification/a1_tpm.tsv')}
    for acc in ['GSE158681','GSE158682']:
        with gzip.open(next((r/'geo'/acc).glob('*TPM_Table.txt.gz')),'rt')as f:
            it=csv.reader(f,delimiter='\t');names=next(it)[3:]
            z=defaultdict(lambda:np.zeros(len(names)))
            for row in it:
                g=good.get(row[0])
                if g and len(multi[g])==1:z[g]+=np.array(row[3:],float)
        for group in sorted({groups[s]for s in names}):
            use=np.array([groups[s]==group for s in names])
            yield group,[s for s,v in zip(names,use)if v],{g:y[use]for g,y in z.items()}
def human(r):
    names=['cwt1','cwt2','cko1','cko2','cko3','cko4']
    y={};bad=set()
    with gzip.open(next((r/'geo/GSE156243').glob('*Salmon*gz')),'rt')as f:
        for a in csv.DictReader(f,delimiter='\t'):
            g=a['gene']
            if g in y:bad.add(g)
            y[g]=np.array([float(a[s])for s in names])
    for g in bad:del y[g]
    return 'org15',names,y
def run(r):
    data=list(animal(r))+[human(r)]
    look='Doc2b Doc2a Syt17 Syt3 Syt7 Syt1 Syt2 Syt9 Syt11 Unc13a Cplx1 Cplx2 Syn1 Sv2a Vamp2'.split()
    out=[];audit=[];sc={};ns={}
    for group,names,z in data:
        arm=np.array(['KO' in s.upper()for s in names])
        assert min(arm.sum(),sum(~arm))>=2
        gs=sorted(g for g,v in z.items() if min(v)>0)
        vals=np.log2(np.array([z[g] for g in gs]))
        center=np.median(vals-vals.mean(1)[:,None],axis=0)
        def dif(x):return x[...,arm].mean(-1)-x[...,~arm].mean(-1)
        shift=dif(vals-center)
        sc[group]={k:(x[~arm].mean(),d) for k,x,d in zip(gs,vals,shift)}
        ns[group]=len(gs)
        for g in look:
            p=g.upper()
            if p not in gs:continue
            og=vals[gs.index(p)]
            for ref in ('median','ref','pan','dropSyn1','dropSv2a','dropVamp2','gaba'):
                syms=mods['ref'].split() if ref.startswith('drop') else mods.get(ref,'').split()
                v=og-(center if ref=='median' else np.log2(sum(z[s.upper()]for s in syms if 'drop'+s!=ref)))
                om=[]
                for j in range(len(names)):
                    keep=np.arange(len(names))!=j
                    om.append(2**(v[keep&arm].mean()-v[keep&~arm].mean()))
                audit.append(dict(group=group,gene=g,reference=ref,nPositive=len(gs),minInput=min(z[p]),ratio=2**dif(v),low=min(om),high=max(om)))
    save('references.tsv',audit)
    for src,dst in [('Syn_H','Syn_C'),('Syn_H','global_H'),('Syn_H','Nestin_H'),('Syn_H','org15'),('Syn_C','org15')]:
        for g in look:
            p=g.upper()
            if p not in sc[src]or p not in sc[dst]:continue
            for match in ['source','alsoDestination']:
                for width in [1,2]:
                    A,D=sc[src][p]
                    cand=[]
                    for q,(a,d) in sc[src].items():
                        if q in [j.upper() for j in panel] or q not in sc[dst]:continue
                        if abs(a-A)>1*width or abs(d-D)>.15*width:continue
                        if match=='alsoDestination' and abs(sc[dst][q][0]-sc[dst][p][0])>width:continue
                        cand.append(sc[dst][q][1])
                    T=sc[dst][p][1]
                    out.append(dict(src=src,dst=dst,gene=g,matching=match,width=width,n=len(cand),source=2**D,transfer=2**T,median=2**np.median(cand)if cand else None,atOrBelow=sum(v<=T for v in cand),down=sum(v<0 for v in cand)))
    save('counterparts.tsv',out)
run(Path(sys.argv[1]))

"""Nnt identity and perturbation specificity in public mouse brain RNA."""
from gclreserve import contrasts, csv, gzip, np, Path, argparse, save
from astrostate import read
import idh1, specificity, tempfile
IDS=['ENSMUSG00000025453','ENSMUSG00000116207']


def reference(paths,out):
    seq={}
    ann={}
    with gzip.open(next(p for p in paths if p.name.endswith('.fa.gz')),'rt')as f:
        for line in f:
            if line.startswith('>'):
                tid=line[1:].split()[0] if 'gene_symbol:Nnt' in line.split() else None
                if tid:
                    seq[tid]=''
                    ann[tid]=(line.split('gene:')[1].split('.')[0],line.split('transcript_biotype:')[1].split()[0])
            elif tid: seq[tid]+=line.strip()
    assert set(a for a,b in ann.values())==set(IDS)
    def longest(s):
        return max((next((j-i for j in range(i+3,len(s)-2,3) if s[j:j+3] in ['TAA','TAG','TGA']),0)//3
                    for i in range(len(s)) if s[i:i+3]=='ATG'), default=0)
    rows=[]
    for tid,t in seq.items():
        other='-'.join(z for f,z in seq.items() if ann[f][0]!=ann[tid][0])
        rows.append([tid,*ann[tid],len(t),longest(t),
                     *(sum(t[i:i+k] not in other for i in range(len(t)-k+1)) for k in (31,75))])
    save(out/'nnt_annotation.tsv','transcript locus_type biotype bases max_complete_ORF_aa exclusive_windows31 exclusive_windows75',rows)
    rows=[]
    for series,c,k in [('GSE158681','S_Ctrl_','S_KO_'),('GSE158681-nestin','N_Ctrl_','N_KO_'),
                       ('GSE158681-null','WT_','KO_'),('GSE158682','CRTX_S_Ctrl_','CRTX_S_KO_')]:
        with gzip.open(next(p for p in paths if p.name.startswith(series.split('-')[0])),'rt')as f:
            r=csv.reader(f,delimiter='\t')
            h=next(r)
            use=[i for i in range(3,len(h)) if h[i].startswith((c,k))]
            ctrl=np.array([h[i].startswith(c) for i in use])
            z={v[0]:np.array([float(v[i]) for i in use]) for v in r if v[0] in ann}
            assert z.keys()==ann.keys()
            for locus in IDS:
                z[locus]=sum(z[t] for t in ann if ann[t][0]==locus)
            for label,x in z.items():
                rows.append([series,label,x[ctrl].mean(),x[~ctrl].mean(),*contrasts(x,ctrl)])
    save(out/'nnt_arms.tsv','series model control_mean loss_mean fold omit_min omit_max pairwise_lower',rows)


def features(paths,arm):
    def text(key):
        return gzip.open(next(p for p in paths if f'_{arm}_filtered_{key}' in p.name),'rt')
    with text('features') as f:
        names=[s.split('\t')[0] for s in f]
    with text('matrix') as f:
        ng,n,nz = map(int,next(t for t in f if not t.startswith('%')).split())
        feat,cell,value=np.fromstring(f.read(),dtype=np.int32,sep=' ').reshape(-1,3).T
    assert ng==len(names) and nz==len(value)
    return np.stack([np.bincount(cell-1,weights=(feat==names.index(g)+1)*value,minlength=n) for g in IDS],axis=1)


def nuclei(out):
    r,paths,d,x,arm=read()
    reference(paths,out)
    counts=np.vstack([features(paths,t) for t in ['ctrl','ko']])
    flags={k:np.column_stack([x[g]>0 for g in s.split()]) for k,s in r.CLASSES.items()}
    rows=[]
    for group in ['all',*flags]:
        for threshold in ([0] if group=='all' else [2,3]):
            use=np.ones(len(d),bool) if threshold==0 else ((flags[group].sum(1)>=threshold)&(d>=500)&
                  ~np.any([v.sum(1)>=2 for k,v in flags.items() if k!=group],axis=0))
            a=arm[use]
            for bins in [0,5,10,20]:
                w=np.ones(len(a))
                if bins:
                    b=np.searchsorted(np.quantile(d[use],np.arange(1,bins)/bins),d[use])
                    if threshold:
                        b=np.unique(np.c_[b,flags[group][use]],axis=0,return_inverse=True)[1].ravel()
                    size=np.bincount(b*2+a,minlength=2*(b.max()+1)).reshape(-1,2)
                    w=size.min(1)[b]/size[b,a]
                for label,u in zip(IDS+['sum'],[counts[:,0],counts[:,1],counts.sum(1)]):
                    def total(v):
                        return np.bincount(a,weights=v,minlength=2)
                    support=total(w)
                    raw=total((w>0)*u[use])
                    avg=total(w*u[use]*1e6/d[use])/support
                    rows.append([group,threshold,bins,label,*support,*raw,*avg,avg[1]/avg[0] if avg[0] else 'NA'])
    save(out/'nnt_nuclei.tsv','population markers bands id control_weight loss_weight ctrl_umi loss_umi ctrl_cpm loss_cpm fold',rows)


def mosaic(directory,out):
    old=idh1.MAIN
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        try:
            idh1.MAIN=['Nnt','Nadk2','Idh2','Aco2','Idh3a']
            idh1.audit(directory,tmp)
        finally:
            idh1.MAIN=old
        with (tmp/'idh1_sensitivity.tsv').open() as f:
            lines=[s for s in f if len(s.split())>6 and s.split()[6] in ['Nnt','Nadk2','Idh2','Aco2','Idh3a']]
        (out/'nnt_robust.tsv').write_text((tmp/'idh1_sensitivity.tsv').read_text().splitlines()[0]+'\n'+''.join(lines))
    holds={}
    def receive(label,weight,nlit,values):
        if nlit==8:holds[label]=values
    old=specificity.TARGETS,specificity.PROBES
    try:
        specificity.TARGETS,specificity.PROBES=['Nnt','Nadk2','Idh2','Wwox'],['Wwox']
        regional=[r for r in specificity.screen(directory,receive) if r[1]=='Wwox']
    finally:
        specificity.TARGETS,specificity.PROBES=old
    save(out/'nnt_regions.tsv','region target n weight litters Nnt_umi Nadk2_umi Nnt_NT Nadk2_NT Nnt_safe Nadk2_safe relative_NT relative_safe Wwox_NT Wwox_safe',regional)
    assert len(holds)==841
    a=np.stack([holds.pop('Wwox'),*holds.values()]).sum(2)
    result=[]
    for i,metric in [(0,'cell'),(4,'count'),(7,'detection')]:
        with np.errstate(divide='ignore',invalid='ignore'):
            v=a[:,:,i:i+3]
            z=v[:,0:1,:]/v[:,1:,:]
            measures=[z[:,:,g] for g in range(3)]+[z[:,:,0]/z[:,:,j] for j in [1,2]]
        for k,r in enumerate(measures):
            ok=np.all(np.isfinite(r)&(r>0),axis=1)
            extreme=(r<=r[0] if k==1 else r>=r[0]).all(1)
            result.append([metric,['Nnt','Nadk2','Idh2','Nnt/Nadk2','Nnt/Idh2'][k],*r[0],ok[1:].sum(),(ok&extreme)[1:].sum()])
    save(out/'nnt_specificity.tsv','metric endpoint fold_NT fold_safe eligible_other other_meeting_rule',result)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mosaic',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    nuclei(args.out)
    mosaic(args.mosaic,args.out)

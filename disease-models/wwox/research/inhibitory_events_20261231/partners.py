"""Shared contexts for A1/GABA-B subunits. Same mouse and mixed bulk used earlier."""
from transfer_a1 import *
from collections import defaultdict
def coding(path,gene):
    d=defaultdict(list)
    with gzip.open(path,'rt')as f:
        for line in f:
            if f'gene_name "{gene}"' not in line:continue
            t=line.rstrip().split('\t')
            if t[2]!='CDS':continue
            attr=dict(re.findall(r'(\w+) "([^"]+)"',t[8]))
            label=attr['transcript_id']+'.'+attr['transcript_version']
            d[label].append((t[6],int(t[3]),int(t[4])))
    return {k:dict(transcript=k,cds_nt=sum(y-x+1 for _,x,y in q),strand=q[0][0],coding_path=','.join(f'{x}-{y}'for _,x,y in sorted(q,reverse=q[0][0]=='-')))for k,q in d.items()}
def study(folder,p47,iso,out):
    human=coding(iso/'Homo_sapiens.GRCh38.113.gtf.gz','GABBR1')
    mouse=coding(folder/'Mus_musculus.GRCm38.92.gtf.gz','Gabbr1')
    paths=[]
    for sp,t in [('GRCm38.92',mouse),('GRCh38.113',human)]:
        for a in t.values():paths.append(dict(ref=sp,**a))
    dump(out/'GB_paths.tsv',paths)
    rows=[];obs=[]
    chosen={l:next(k for k,t in mouse.items() if t['cds_nt']==3*n)for l,n in [('A960',960),('B844',844)]}
    for acc,name,tag,samples,g,total,a in matrices(folder,p47):
        if tag=='all':continue
        targets='GABBR1 GABBR2 ADORA1 KCNJ3 KCNJ6 KCTD8 KCTD12 KCTD16 GNAO1 SYT1 SYT2 SNAP25'.split()
        if tag=='coding':
            with gzip.open(next(folder.glob(acc+'*gz')),'rt')as f:
                found={r['Name']:np.array([float(r[k])for k in samples])for r in csv.DictReader(f,delimiter='\t') if r['Name']in mouse}
            for h,t in chosen.items():a[h]=found[t]
            a['AB']=a['A960']+a['B844']
            targets+=list(chosen)+['AB']
        for k in targets:
            if k not in a:continue
            meta=dict(study=acc,model=name,method=tag,key=k)
            for i,n in enumerate(samples):obs.append(dict(**meta,label=n,loss=int(g[i]),level=a[k][i]))
            if min(a[k])<=0:continue
            refs={'library':total,'synaptic':np.prod([a[t]for t in ('SYN1','SYP','SYT1')],axis=0)**(1/3)}
            refs.update({l:a[l]for l in ['GABBR1','GABBR2','A960','B844','ADORA1','KCTD12'] if l in a and l!=k and min(a[l])>0})
            for label,den in refs.items():
                u=a[k]/den
                def fold(keep):return 2**(np.mean(np.log2(u[g&keep]))-np.mean(np.log2(u[~g&keep])))
                count=np.arange(len(g))
                v=[fold(count!=i)for i in count]
                pairs=u[g,None]/u[None,~g]
                rows.append(dict(**meta,ref=label,n_ctrl=(~g).sum(),n_loss=g.sum(),ctrl=u[~g].mean(),loss=u[g].mean(),fold=fold(count>=0),lo=min(v),hi=max(v),lower=int((pairs<1).sum()),pairs=pairs.size))
    for label,q in [('contrast',rows),('level',obs)]:dump(out/('GB_'+label+'.tsv'),[serial(r) for r in q])
if __name__=='__main__':study(*map(Path,sys.argv[1:]))

"""Public P17 TPM sensitivity. From root, python3 branch276.py OUTPUT."""
from tissue176 import READER,gzip,re,csv,importlib,sys,np,Path
from junction215 import write_table
from collections import defaultdict
def save(out,k,header,rows):
    write_table(out/(k+'276.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def pinned():
    spec=importlib.util.spec_from_file_location('public_reader',READER)
    r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
    return r,r.check_inputs()
A,B='SLC4A8','SLC4A10'
def design(paths,genes):
    labels={}
    with gzip.open(next(p for p in paths if p.name.endswith('.fa.gz')),'rt')as f:
        for line in f:
            if not line.startswith('>'):continue
            g=re.search(r'gene_symbol:(\S+)',line)
            if g and g[1].upper()in genes:
                labels[line[1:].split('.')[0]]=(g[1].upper(),re.search(r'transcript_biotype:(\S+)',line)[1])
    for study,s,c,w in [('GSE158681','S_Ctrl_','S_KO_',5),('GSE158681-nestin','N_Ctrl_','N_KO_',4),
                        ('GSE158681-null','WT_','KO_',5),('GSE158682','CRTX_S_Ctrl_','CRTX_S_KO_',7)]:
        with gzip.open(next(p for p in paths if p.name.startswith(study.split('-')[0])),'rt')as f:
            reader=csv.reader(f,delimiter='\t');head=next(reader)
            assert head[:3]==['Name','Length','EffectiveLength']
            use=[i for i in range(3,len(head))if head[i].startswith((s,c))]
            ctrl=np.array([head[i].startswith(s)for i in use]);assert len(use)==w
            data={}
            for line in reader:
                tid=line[0].split('.')[0]
                if tid not in labels:continue
                g,k=labels[tid];assert tid not in data
                data[tid]=(g,k,float(line[2]),np.array([float(line[i])for i in use]))
        yield study,ctrl,data

def fold(v,c):
    if (v<=0).any() or not np.isfinite(v).all():return np.nan
    l=np.log2(v)
    return 2**(l[~c].mean()-l[c].mean())
def run(out):
    _,paths=pinned()
    totals=[];parts=[];tests=[]
    for study,c,data in design(paths,[A,B]):
        for scale in ['TPM','effective']:
            agg={}
            for g in [A,B]:
                z=defaultdict(list)
                for i,(gene,k,n,x) in data.items():
                    if gene==g:z[k].append((i,x*(n if scale=='effective' else 1)))
                t=sum(x for vs in z.values() for i,x in vs)
                assert np.all(t>0)
                for k,vs in z.items():
                    r=sum(x for i,x in vs);agg[g,k]=r
                    parts.append([study,scale,g,k,len(vs),r[c].mean(),r[~c].mean(),(r[c]/t[c]).mean(),(r[~c]/t[~c]).mean(),fold(r,c)])
            for use in ['all','coding']:
                sel={i:(g,k,x*(n if scale=='effective'else 1))for i,(g,k,n,x)in data.items() if use=='all' or k=='protein_coding'}
                a,b=[sum(t for gene,_,t in sel.values()if gene==g)for g in (A,B)]
                val=fold(a/b,c);drop=[]
                for i,(g,k,x)in sel.items():
                    xx,yy=(a-x,b) if g==A else (a,b-x)
                    f=fold(xx/yy,c)if (yy>1e-10).all() and (xx>1e-10).all() else np.nan
                    tests.append([study,scale,use,g,i,k,np.mean(x[c]),np.mean(x[~c]),val,f])
                    drop.append(f)
                totals.append([study,scale,use,val,np.nanmin(drop),np.nanmax(drop),sum(np.isfinite(drop))])
    save(out,'parts','group weight target type n_transcripts ctrl_avg ko_avg ctrl_fraction ko_fraction fold',parts)
    save(out,'omit','group weight scope omitted_gene removed biotype ctrl_avg ko_avg before after',tests)
    save(out,'bound','group weight scope ratio delete_min delete_max resolved',totals)

if __name__=='__main__':run(Path(sys.argv[1]))

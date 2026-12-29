"""Direct junction support in two external mouse cortical references.
python3 junction192.py J183 OUT V182. Ratios are indices and may exceed one.
"""
from cell183 import columns,panel,match,areas,groups
from iso181 import *
from visual182 import load as vload,order,clock
root=Path(__file__).parent
coords=[(46398248,46427345),(46428280,46435157),(46435347,46437271)]
def arrays(active):
    valid={str(j):coords.index((int(r['start']),int(r['end']))) for j,r in active.items()
           if r['chrom']=='chr7' and r['strand']=='+' and (int(r['start']),int(r['end'])) in coords}
    assert sorted(valid.values())==[0,1,2],valid
    return valid

def junction(cache):
    for line in (root/'stream183.sha256').read_text().splitlines():
        h,f=line.split()
        if 'ALL.MM' not in f and (cache/f).exists():assert digest(cache/f)==h
    meta=columns(cache)
    idx={i.encode():j for i,j in arrays(panel(cache)).items()}
    mat=np.zeros((len(meta),3),int)
    h=hashlib.sha256()
    with gzip.open(cache/'subset183.tsv.gz','rb') as f:
        for line in f:
            h.update(line)
            row,_,rest=line.partition(b'\t')
            if row in idx:
                j,n=map(int,rest.split())
                mat[j-1,idx[row]]+=n
    assert h.hexdigest()=='74bfb7364931602401aae2471905c1955140a5aa4ffed5ef73ae37eae78ec1c3'
    return meta,mat

def ribo(cache):
    for line in (root/'visual182.sha256').read_text().splitlines():
        h,f=line.split()
        assert digest(cache/f)==h
    labels,meta,idx,_,_=vload(cache)
    site={}
    with gzip.open(next(cache.glob('sra.junctions*.RR.gz')),'rt')as f:
        next(f)
        for i,line in enumerate(f,1):
            if not line.startswith('chr7\t'):continue
            chrom,a,b,_,s,*more=line.split('\t',6)
            site[i]=dict(chrom=chrom,start=a,end=b,strand=s)
    wanted=arrays(site)
    mat=np.zeros((len(meta),3),int)
    with gzip.open(next(cache.glob('sra.junctions*.MM.gz')),'rt') as f:
        dims=next(x for x in f if not x.startswith('%'))
        assert list(map(int,dims.split()[:2]))==[i,len(meta)]
        for row in f:
            k,_,rest=row.partition('\t')
            if k in wanted:
                j,n=map(int,rest.split());mat[j-1,wanted[k]]+=n
    return idx,mat

def analyze(cache,out,v):
    meta,w=junction(cache)
    ids=match(meta)
    donors=np.array([r['donor_id'] for r in meta])
    rows=[];pairs=[]
    def ratio(den,num):
        return num/den if den else 'NA'
    def add(study,region,name,units,a):
        b=a.sum(0)
        rows.append([study,region,name,len(set(units)),len(a),*b,*(np.sum(a>0,axis=0)),ratio(b[0],b[1]),ratio(b[0],b[2]),ratio(b[1],b[2])])
    for area in areas:
        for g in groups:
            ix=ids[area,g]
            add('GSE115746',area,g,donors[ix],w[ix])
        for comp in ['Sst','EX']:
            j,k=[ids[area,a] for a in ('Pvalb',comp)]
            for cutoff in [1,10,30]:
                for edge in [1,2]:
                    diffs=[]
                    for d in sorted(set(donors[j])&set(donors[k])):
                        t,u=(w[x[donors[x]==d]].sum(0) for x in (j,k))
                        if min(t[0],u[0])<cutoff:continue
                        diffs.append(t[edge]/t[0]-u[edge]/u[0])
                    pairs.append([area,comp,cutoff,edge,len(diffs),sum(x>0 for x in diffs),np.median(diffs) if diffs else 'NA'])
    idx,mat=ribo(v)
    for g in order:
        for c in (*clock,'all'):
            ix=idx[g,c] if c!='all' else np.concatenate([idx[g,b] for b in clock])
            add('GSE77243',c,g,ix,mat[ix])
    write_table(out/'junction192.tsv','study context class donors_or_libraries n shared first second cells_shared cells_first cells_second first_index second_index second_over_first',rows)
    write_table(out/'within192.tsv','region comparison min_shared edge donors PV_higher median_delta',pairs)
if __name__=='__main__':analyze(*map(Path,sys.argv[1:]))

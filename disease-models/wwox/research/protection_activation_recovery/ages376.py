"""Public Kcnc1 transcript estimates by age and broad class. Input cache as cell258.py, Kcnc1 replacing Slc4a4."""
from cell258 import files,gzip,Path,hashlib,np,re,sys,defaultdict,ratio
from work373 import dump
panel="Gad1 Gad2 Slc32a1 Sst Slc17a7 Aqp4 Mbp Pdgfra Acta2 Cx3cr1 Nptx2 Acan Kcnc2 Kcnq5 Gpx1".split()
def load(b):
    ref='gencode.vM21.Kcnc1.gtf'
    hashes={k:v for k,v in files.items()if k.endswith('.gz')}
    hashes[ref]='fad2e8081eedbbda89b4a62c0db81dbf8ed7523ee11d93973ba5101ed212d3d1'
    for k,h in hashes.items():
        assert hashlib.sha256((b/k).read_bytes()).hexdigest()==h
    labels={}
    for l in (b/ref).read_text().splitlines():
        p=l.split('\t')
        if p[2]=='transcript':
            labels[re.search('transcript_name "([^"]+)',p[8])[1]]=re.search('transcript_id "([^"]+)',p[8])[1]
    assert labels=={'Kcnc1-201':'ENSMUST00000025202.7','Kcnc1-203':'ENSMUST00000160433.2','Kcnc1-202':'ENSMUST00000160234.1'}
    with gzip.open(b/'features.tsv.gz','rt')as f:genes=[line.strip().split('\t')for line in f]
    with gzip.open(b/'barcodes.tsv.gz','rt')as f:cols=[line.strip().split('::')for line in f]
    idx={i+1:int(name[-3:])-201 for i,(ident,name) in enumerate(genes)if ident=='ENSMUSG00000058975.7'}
    assert len(idx)==3 and set(idx.values())=={0,1,2}
    for i,(gid,name) in enumerate(genes,1):
        if name.startswith('Pvalb-'):idx[i]=3
        symbol=name.rsplit('-',1)[0]
        if symbol in panel:idx[i]=5+panel.index(symbol)
    assert 3 in idx.values()
    z=np.zeros((len(cols),5+len(panel)))
    with gzip.open(b/'matrix.mtx.gz','rb') as f:
        assert b'MatrixMarket' in next(f)
        a,c,n=map(int,next(f).split());assert (a,c)==(len(genes),len(cols))
        for row,line in enumerate(f,1):
            i,j,v=line.split();i=int(i);j=int(j)-1;v=float(v)
            z[j,4]+=v
            if i in idx:z[j,idx[i]]+=v
        assert row==n
    return z,cols
def run(b,out):
    z,cols=load(b)
    detail=[]
    for (age,animal,reg,major,mid,sub),row in zip(cols,z):
        if reg in ['VisCortex','Hippocampus']:
            detail.append([reg,age,animal,sub,*row])
    dump(out/'source376.tsv','region age animal subclass short other long Pvalb total '+' '.join(panel),detail)
    z=z[:,:5]
    gg=defaultdict(list)
    for k,(age,animal,reg,major,mid,sub) in enumerate(cols):
        if reg not in ['VisCortex','Hippocampus']:continue
        label='I' if mid=='InhibNeuron' and sub=='InhibNeuron' else 'E' if mid=='ExciteNeuron' else 'other'
        gg[reg,age,animal,label].append(k)
        gg[reg,age,animal,'all'].append(k)
    a=[];r={}
    for key,ids in sorted(gg.items()):
        s,proc,l,pv,den=z[ids].sum(0)
        ref=z[gg[(*key[:3],'all')]].sum(0)
        share=ratio(s+l,ref[0]+ref[2])
        frac=ratio(l,l+s)
        metrics=[frac,share,ratio(l,ref[2]),ratio((l+s)*1e6,den),ratio(l*1e6,den),ratio(l,pv)]
        r[key]=[s,l,frac,share]
        a.append([*key,len(ids),den,s,proc,l,pv,*metrics])
    dump(out/'ages376.tsv','region age animal group columns total short other long Pvalb long_share coding_contribution long_contribution coding_pm long_pm long_to_Pvalb',a)
    q=[]
    for reg,age in sorted({k[:2]for k in r}):
        animals=sorted({k[2] for k in r if k[:2]==(reg,age)})
        assert len(animals)==2
        for g in ['I','E','all']:
            z=np.array([r[reg,age,m,g]for m in animals])
            q.append([reg,age,g,len(z),*z[:,:2].sum(0),*z[:,2],z[:,2].mean(),ratio(z[:,1].sum(),z[:,:2].sum()),z[:,3].mean()])
    dump(out/'pool376.tsv','region age group n short long first_fraction second_fraction mean_fraction pooled_fraction mean_contribution',q)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))

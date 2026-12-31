"""Public P17 data sensitivity. Run from root with cycle 276 reference inputs plus Ensembl mouse GTF release 92."""
from branch276 import design,fold,pinned,np,csv,gzip,Path,sys,re
from work373 import dump
from collections import Counter
import hashlib,itertools
def run(gtf,out):
    assert hashlib.sha256(gtf.read_bytes()).hexdigest()=='2d60a8dd1ce98c88dbd4419f40044ecd55f0faa644d2da233683f827641d4b6b'
    lengths=Counter();version={}
    with gzip.open(gtf,'rt')as f:
        for line in f:
            if 'gene_name "Kcnc1";' not in line:continue
            u=line.split('\t')
            if u[2]!='CDS':continue
            t=re.search('transcript_id "([^"]+)',u[8])[1]
            lengths[t]+=int(u[4])-int(u[3])+1
            version[t]=int(re.search('transcript_version "([^"]+)',u[8])[1])
    short,long='ENSMUST00000025202','ENSMUST00000160433'
    assert dict(lengths)=={short:511*3,long:585*3} and version=={short:7,long:2}
    ref={(v['study'],v['transcript']):float(v['ratio'])for v in csv.DictReader(Path(__file__).with_name('isoform324.tsv').open(),delimiter='\t') if v['gene']=='KCNC1'}
    _,paths=pinned()
    output=[]
    for st,c,x in design(paths,['KCNC1','KCNC2','PVALB','GAD1','GAD2','SLC32A1','SYT2']):
        l=x[long][-1];s=x[short][-1]
        assert all(abs(ref[st,k]-fold(x[k][-1],c))<1e-6 for k in (long,short))
        def aggregate(g):
            return sum(v for u,k,_,v in x.values()if u==g and k=='protein_coding')
        assert np.allclose(l+s,aggregate('KCNC1'))
        den={'raw':np.ones_like(l),'short':s,'coding':l+s,'inhibitory':np.exp(np.mean([np.log(aggregate(g))for g in ['GAD1','GAD2','SLC32A1']],axis=0))}
        for g in ('KCNC2','PVALB','SYT2'):den[g]=aggregate(g)
        for k,r in den.items():
            v=l/r
            t=fold(v,c)
            assert t>0
            alt=[]
            for j in range(len(c)):
                b=np.arange(len(c))!=j
                alt.append(fold(v[b],c[b]))
            lab=np.zeros_like(c)
            options=[]
            for inds in itertools.combinations(range(len(c)),int(c.sum())):
                lab[:]=False;lab[list(inds)]=True
                options.append(fold(v,lab))
            output.append([st,k,c.sum(),(~c).sum(),fold(s,c),t,min(alt),max(alt),int(sum(np.abs(np.log(options))>=abs(np.log(t))-1e-10)),len(options),float(max(v[~c])<min(v[c]))])
    dump(out/'paths375.tsv','study denominator nWT nLoss short_fold long_relative omit_min omit_max extreme assignments separated',output)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))

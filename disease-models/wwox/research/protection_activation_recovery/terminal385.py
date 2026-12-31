"""Mouse release 92 annotation and P17 neuronal deletion hippocampal nuclei. GTF NUC OUT."""
from synapsin385 import *
from collections import Counter,defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'presynaptic_nad_20261229'))
from nuclei import read
import hashlib
def main(gtf,q,out):
    assert hashlib.sha256(gtf.read_bytes()).hexdigest()=='2d60a8dd1ce98c88dbd4419f40044ecd55f0faa644d2da233683f827641d4b6b'
    cds=defaultdict(list);label={}
    with gzip.open(gtf,'rt')as f:
        for line in f:
            if '\tCDS\t' not in line or 'transcript_biotype "protein_coding";' not in line:continue
            u=line.split('\t')
            g=re.search('gene_name "([^"]+)',u[8])
            if not g or g[1].upper()not in focus:continue
            t=re.search('transcript_id "([^"]+)',u[8])[1]
            cds[t].append((u[0],int(u[3]),int(u[4]),u[6]))
            label[t]=g[1].upper()
    rows=[]
    for t,b in cds.items():
        others=[v for v in cds if v!=t and label[v]==label[t]]
        comp=[v for v in others if cds[v]==b]
        length=sum(y-x+1 for _,x,y,_ in b)
        rows.append([label[t],t,len(b),length,length//3,length%3,','.join(comp) or '-'])
    dump(out/'cds385.tsv','gene transcript segments CDS_nt residues remainder identical_CDS',sorted(rows))
    names,idx,a,ko,dup=read(q)
    assert a.shape==(31017,6102)and a.sum()==35140164
    sel=['UNC13A','STXBP1','UNC13B','STXBP2','SYN2','SYN3','SYP']
    val=lambda g:a[idx[g]].astype(float)
    hit=lambda m:sum((val(g)>0).astype(int)for g in m.split())
    inh=hit('GAD1 GAD2 SLC32A1')
    exc=hit('SLC17A7 CAMK2A SATB2 NEUROD6')
    n=a.sum(axis=0)
    state=(hit('DCX SOX11')>0)*1+2*hit('CALB1')
    extra=hit('CCK')+2*hit('PVALB')
    ans=[]
    for gate,keep in [('inh',(inh>=2)&(exc<2)),('tight',(inh>=2)&(exc==0)),('exc',(exc>=2)&(inh==0)),('all',n>0)]:
        for policy in ['none','depth','state','extra']:
            cuts=np.quantile(n[keep],np.arange(1,11)/10)[:-1]
            tag=np.zeros_like(n) if policy=='none' else np.searchsorted(cuts,n)
            if policy in ('state','extra'):tag=tag*4+state
            if policy=='extra':tag=tag*4+extra
            w=np.zeros(len(n))
            for k in np.unique(tag[keep]):
                groups=[np.where(keep&(tag==k)&(ko==v))[0]for v in [0,1]]
                m=min(map(len,groups))
                if m:
                    for h in groups:w[h]=m/len(h)
            for gene in sel:
                def per(g,k):
                    s=w*(ko==k)
                    return (s@val(g))/(s@n)*1e6
                x,y=per(gene,0),per(gene,1)
                v,u=per('STXBP1',0),per('STXBP1',1)
                ans.append([gate,policy,gene,dup[gene],sum(keep&~ko),sum(keep&ko),round(w.sum()/2),int(sum(val(gene)[keep&~ko])),int(sum(val(gene)[keep&ko])),x,y,y/x if x else 'NA',y*v/x/u if x and u else 'NA'])
    dump(out/'nuclei385.tsv','gate balance gene labels ctrl loss mass raw_ctrl raw_loss CPM0 CPM1 ratio relative_STXBP1',ans)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))

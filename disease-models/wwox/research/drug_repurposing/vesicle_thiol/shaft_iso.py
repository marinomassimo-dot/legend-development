"""Path-level mouse estimates, human cDNA observability, and matched transcript-length challenge."""
from tools_vt import *
import numpy as np
from mouse_data import models
from collections import defaultdict
from identity import fasta
from carrier import data
import re,gzip,json

def audit(cache,old):
    tx=json.loads((cache/'human_paths.json').read_text())
    short=tx['ENST00000249289.5']['seq'];cut=207
    assert tx['ENST00000249289.5']['exon'][0]==[128862856,128863062]
    refs=defaultdict(list)
    for k in (25,31,43,61,81):
        for start in range(k//2-4,k//2+6):
            w=short[cut-start:cut+k-start]
            refs[k].append(w)
    comp=str.maketrans('ACGT','TGCA')
    rows=[]
    sizes=defaultdict(list)
    core=short[cut-6:cut+6]
    for h,s in fasta(old/'cdna.99.gz'):
        s=s.upper()
        m=re.search(r'gene_symbol:(\S+)',h)
        g=m[1] if m else '-'
        if m and 'transcript_biotype:protein_coding ' in h+' ':sizes[g].append(len(s))
        if core not in s and core.translate(comp)[::-1] not in s:continue
        for k,words in refs.items():
            n=sum(any(t in s for t in (w,w.translate(comp)[::-1])) for w in words)
            if n:rows.append([k,g,h.split()[0],n])
    write('shaft_overlap','length gene transcript center_words_of10',sorted(rows))
    return sizes

def test(groups,sizes):
    out=[]
    for group,labs,z,c,k in groups:
        v=sorted(g for g in z if g in sizes and min(z[g][c+k])>0)
        t=np.stack([z[g][c+k] for g in v])
        effect=np.log2(t[:,len(c):]).mean(1)-np.log2(t[:,:len(c)]).mean(1)
        for choice,fn in [('median',np.median),('max',max)]:
            length=np.log2([fn(sizes[g])for g in v])
            for scheme,base in [('control',t[:,:len(c)]),('pooled',t)]:
                expr=np.log2(base).mean(1)
                for target in ['ATP6V1F','ATP6V1D']:
                    j=v.index(target)
                    dist=np.hypot(expr-expr[j],length-length[j])
                    order=[i for i in np.argsort(dist,kind='stable') if not v[i].startswith('ATP6')]
                    for n in (10,30,100):
                        s=order[:n]
                        out.append([group,target,choice,scheme,len(v),len(s),2**length[j],2**expr[j],2**effect[j],2**np.median(effect[s]),2**(effect[j]-np.median(effect[s])),sum(effect[s]<=effect[j]),dist[s[-1]]])
    write('shaft_length','group gene length base n_available matched bases abundance fold median_fold relative at_or_below max_distance',out)

def main(cache,old,files):
    human=audit(cache,old)
    group,labs,z,_,a,b=next(data(files))
    c,k=[[i for i,n in enumerate(labs)if n.startswith(p)]for p in (a,b)]
    groups=[(group,labs,z,c,k)]
    a=np.load(cache/'rna.npz')
    labels=list(a['sample'])
    ann={}
    with gzip.open(files/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz','rt') as f:
        for l in f:
            if '\ttranscript\t' not in l or 'gene_name "' not in l:continue
            u=dict(re.findall(r'(\w+) "([^"]+)"',l))
            ann[u['transcript_id']+'.'+u['transcript_version']]=u['gene_name'].upper(),u['transcript_biotype']
    sizes=defaultdict(list);m=[]
    d={g.upper():x for g,x in zip(a['genes'],a['tpm'])}
    for model,(a1,a2)in models.items():
        c,k=[[i for i,n in enumerate(labels)if n.startswith(p)] for p in (a1,a2)]
        m.append((model,labels,d,c,k))
    path=load('path_inventory.tsv','species transcript');out=[];modes=[]
    for acc in ('GSE158681','GSE158682'):
        targets={}
        with gzip.open(next((files/'geo'/acc).glob('*TPM_Table.txt.gz')),'rt')as h:
            it=csv.reader(h,delimiter='\t');labs=next(it)[3:]
            for r in it:
                if r[0]not in ann:continue
                g,kind=ann[r[0]]
                if acc=='GSE158681' and kind=='protein_coding':sizes[g].append(int(r[1]))
                if g in ('ATP6V1D','ATP6V1F'):targets[r[0]]=np.array(r[3:],float)
        for group,(a1,a2)in models.items():
            c,k=[[i for i,n in enumerate(labs)if n.startswith(p)] for p in (a1,a2)]
            if not c:continue
            agg=defaultdict(lambda:np.zeros(len(labs)))
            for t,x in targets.items():
                g,kind=ann[t];q=path['mouse',t]
                out.append([group,g,t,kind,q['residues'],x[c].mean(),x[k].mean()])
                for mode,ok in [('all',True),('complete',q['complete_model']=='1'),('length',q['residues']==('119' if g.endswith('F') else '247'))]:
                    if ok:agg[mode,g]+=x
            for mode in ('all','complete','length'):
                f,v=[agg[mode,g]for g in ('ATP6V1F','ATP6V1D')]
                for lab,x in [('F',f),('D',v),('F_D',f/v)]:
                    assert min(x[c+k])>0
                    def est(i):return 2**(np.log2(x[[u for u in k if u!=i]]).mean()-np.log2(x[[u for u in c if u!=i]]).mean())
                    loo=[est(i)for i in c+k]
                    modes.append([group,mode,lab,est(-1),min(loo),max(loo)])
    write('shaft_source','group gene transcript kind residues ctrl_mean_TPM loss_mean_TPM',out)
    write('shaft_paths','group mode feature ratio omit_min omit_max',modes)
    tests=[]
    for units,ref in [(groups,human),(m,sizes)]:
        test(units,ref)
        tests.extend(list(tsv('shaft_length.tsv')))
    write('shaft_length',' '.join(tests[0]),[list(x.values())for x in tests])
if __name__=='__main__':main(*map(Path,sys.argv[1:]))

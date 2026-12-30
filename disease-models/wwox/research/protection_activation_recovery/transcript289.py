"""Public P17 transcript sensitivity. Run transcript289.py OUT using pinned input files for 276.
The effective length column is a deposited sample-independent proxy, not a reconstruction of reads.
"""
import numpy as np
from pathlib import Path
import sys,gzip
from collections import defaultdict
from branch276 import design,pinned,fold
from interaction249 import dump
def check(tpm,cls):
    vals=[fold(tpm[omit],cls[omit])for omit in (~np.eye(len(cls),dtype=bool))]
    return [fold(tpm,cls),min(vals),max(vals)]
def sequence(paths,tx):
    path=next(p for p in paths if p.name.endswith('.fa.gz'))
    seq=defaultdict(str)
    with gzip.open(path,'rt')as f:
        for line in f:
            if line.startswith('>'):tid=line[1:].split('.')[0]
            elif tid in tx:seq[tid]+=line.strip().upper()
    assert set(seq)==set(tx)
    def words(t,k):return [seq[t][i:i+k]for i in range(len(seq[t])-k+1)]
    per={t:[] for t in seq}
    for k in (31,75,100):
        index=defaultdict(set)
        for t in seq:
            for w in words(t,k):index[w].add(t)
        for t in seq:
            s=words(t,k)
            per[t].append(np.mean([len(index[w])==1 for w in s]))
    return [[t,*tx[t][:2],len(seq[t]),*per[t]] for t in sorted(seq)]
def main(out):
    tx=[];agg=[];frag=[]
    paths=pinned()[1];prev=None
    for study,c,data in design(paths,['SNPH','MYO6']):
        if prev is not None:assert set(data)==prev
        prev=set(data)
        for tid,(g,b,L,v)in data.items():
            total=sum(x for gg,bb,ll,x in data.values()if gg==g)
            tx.append([study,g,tid,b,L,v[c].mean(),v[~c].mean(),v[~c].mean()-v[c].mean(),fold(v,c),np.mean((v/total)[c]),np.mean((v/total)[~c])])
        for weight in ('TPM','effective_length'):
            for remove in ['all','coding','drop_retained']+list(sorted(data)):
                if remove in data and data[remove][3].sum()==0:continue
                values=defaultdict(lambda:np.zeros(len(c)))
                for t,(g,b,L,v)in data.items():
                    if remove==t or (remove=='coding'and b!='protein_coding')or (remove=='drop_retained'and b=='retained_intron'):continue
                    values[g]+=v if weight=='TPM'else v*L/1000
                A,B=values['SNPH'],values['MYO6']
                agg.append([study,weight,remove,c.sum(),(~c).sum(),fold(A,c),fold(B,c),*check(A/B,c)])
            for gene in ['SNPH','MYO6']:
                g=sum(v*(1 if weight=='TPM'else L/1000)for gg,b,L,v in data.values()if gg==gene)
                pc=sum(v*(1 if weight=='TPM'else L/1000)for gg,b,L,v in data.values()if gg==gene and b=='protein_coding')
                h=pc/g
                frag.append([study,weight,gene,h[c].mean(),h[~c].mean(),*check(h,c)])
    dump(out/'annot289.tsv','study gene transcript biotype effective_length mean_ctrl mean_ko delta ratio frac_ctrl frac_ko',tx)
    dump(out/'contrast289.tsv','study weight keep_or_remove_id ctrl ko Snph Myo6 ratio loo_min loo_max',agg)
    dump(out/'share289.tsv','study weight gene pc_ctrl pc_ko ratio loo_min loo_max',frag)
    dump(out/'overlap289.tsv','transcript gene biotype length fraction_distinct31 fraction_distinct75 fraction_distinct100',sequence(paths,data))
if __name__=='__main__':main(Path(sys.argv[1]))

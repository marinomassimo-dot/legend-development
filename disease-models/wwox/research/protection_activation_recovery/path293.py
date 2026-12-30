"""Public mouse only. Run path293.py CACHE OUT with the same r92 files as nterm292.py."""
import sys,csv,math
from collections import defaultdict
from pathlib import Path
import numpy as np
from branch276 import design,pinned
from reads292 import panel,fasta,runs
from interaction249 import dump
def check(cache,out):
    words,ref=panel(cache)
    idx=defaultdict(list)
    for w,k in words.items():
        idx[w[:15]].append((w,k,0));idx[w[15:]].append((w,k,15))
    hits=defaultdict(set)
    for t,s in fasta(ref):
        a=s.encode()
        for seed,values in idx.items():
            pos=a.find(seed)
            while pos>=0:
                for w,k,i in values:
                    b=a[pos-i:pos-i+30]if pos>=i else b''
                    if len(b)==30:
                        d=sum(u!=v for u,v in zip(b,w))
                        if d<=1:hits[k,d].add(t)
                pos=a.find(seed,pos+1)
    report=[]
    for k in sorted(set(words.values())):
        exact,near=hits[k,0],hits[k,1]
        report.append([k,len(exact),len(near-exact),','.join(sorted(near-exact))or '-'])
    dump(out/'neighbor293.tsv','tag exact_transcripts extra_one_base extra_ids',report)
def sensitivity(out):
    m={r['transcript']:r for r in csv.DictReader(open(out/'coding292.tsv'),delimiter='\t')if r['gene']=='SCN8A'}
    rec=[]
    for study,c,data in design(pinned()[1],['SCN8A']):
        for filt in ['both','18','short','short5934','only5934','left','right']:
            keep={}
            for t,r in m.items():
                tags=set(r['signature'].split(','))
                if filt in ('short','short5934')and 'Scn8a_11_short'not in tags:continue
                if filt=='18' and 'Scn8a_18_right'not in tags:continue
                if filt.endswith('5934')and r['coding_bases']!='5934':continue
                for a in ('D','N'):
                    if all('Scn8a_'+a+'_'+side in tags for side in {'left':'L','right':'R'}.get(filt,'LR')):keep[t]=a
            for scale in ['TPM','effective']:
                for drop in ['none']+sorted(keep):
                    vals=[sum((data[t][-1]*(1 if scale=='TPM'else data[t][2])for t in keep if keep[t]==a and t!=drop),np.zeros(len(c)))for a in ['D','N']]
                    if np.min(vals[0]+vals[1])<=0 or any(v.sum()==0 for v in vals):continue
                    y=100*vals[0]/(vals[0]+vals[1])
                    def diff(m):return y[m&~c].mean()-y[m&c].mean()
                    v=[diff(k)for k in ~np.eye(len(c),dtype=bool)]
                    rec.append([study,scale,filt,drop,len(keep)-(drop!='none'),y[c].mean(),y[~c].mean(),diff(np.ones(len(c),bool)),min(v),max(v)])
    dump(out/'path293.tsv','study scale filter omit_transcript n control_pc loss_pc pp drop_min drop_max',rec)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    sensitivity(out);check(cache,out)

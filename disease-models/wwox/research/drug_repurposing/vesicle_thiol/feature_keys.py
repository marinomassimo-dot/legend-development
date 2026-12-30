"""Private scratch marker generation, anonymous aggregate counts only. No raw reads or sequence output to the project."""
from tools_vt import *
from collections import defaultdict,Counter
import json
def build(cache):
    tx=json.loads((cache/'human_paths.json').read_text())
    grp=defaultdict(set);jn=defaultdict(set);support=defaultdict(set);freq=Counter()
    for t,b in tx.items():
        s=b['seq'];g=b['g']
        if not s:continue
        for p in range(len(s)-24):
            u=s[p:p+25]
            if set(u)<=set('ACGT'):grp[u].add(g);freq[u]+=1
        cut=0
        for (start,end),(s0,e0)in zip(b['exon'],b['exon'][1:]):
            cut+=end-start+1
            u,v=(end,s0) if b['strand']=='+' else(start,e0)
            k=f"{g}:{b['chrom']}:{u}:{v}"
            support[k].add(t)
            for offset in range(8,18):
                if cut<offset or cut+25-offset>len(s):continue
                jn[s[cut-offset:cut+25-offset]].add(k)
    with (cache/'words.txt').open('w')as f:
        for u,genes in sorted(grp.items()):
            if len(genes)!=1:continue
            f.write(u+' '+next(iter(genes))+' '+(next(iter(jn[u])) if len(jn.get(u,()))==1 else '-')+'\n')
    tally=Counter()
    if not (cache/'valid.txt').exists():return
    with (cache/'valid.txt').open()as f:
        for r in f:
            u,g,j=r.rstrip().split();tally[j]+=1
    rows=[]
    for j in sorted(support):
        paths=sorted(support[j])
        comp=[t for t in paths if tx[t].get('complete') and tx[t]['pep'].startswith('M') and '*' not in tx[t]['pep']]
        rows.append((j,tally[j],','.join(map(str,sorted(set(len(tx[t]['pep'])for t in comp)))),len(paths),len(comp),','.join(paths)))
    write('archived_junctions','feature valid_words compatible_aa annotated_paths complete_paths transcripts',rows)
if __name__=='__main__':build(Path(sys.argv[1]))

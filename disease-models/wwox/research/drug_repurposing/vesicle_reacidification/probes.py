"""Generate gene and junction feature keys from a public cDNA reference. No study sequences exported."""
from annotation import *
K=25
def gen(txb):
    allx=defaultdict(set);jn=defaultdict(set);desc={}
    for t,b in txb.items():
        g=b['g'];seq=b['seq']
        if not seq:continue
        for i in range(len(seq)-K+1):
            x=seq[i:i+K]
            if set(x)<=set('ACGT'):allx[x].add(g)
        cut=0
        for (start,end),(s,e) in zip(b['exon'],b['exon'][1:]):
            cut+=end-start+1
            if cut<12 or len(seq)-cut<13:continue
            u,v=(end,s) if b['strand']=='+' else (start,e)
            k=f"{g}:{b['chrom']}:{u}:{v}"
            x=seq[cut-12:cut+13]
            if not set(x)<=set('ACGT'):continue
            jn[x].add(k)
            desc.setdefault(k,[]).append(t)
    return allx,jn,desc
if __name__=='__main__':
    cache=Path(sys.argv[1]);tx=json.loads((cache/'human.json').read_text())
    allx,jn,desc=gen(tx)
    with (cache/'candidates.txt').open('w') as f:
        for x,s in sorted(allx.items()):
            if len(s)!=1:continue
            f.write(x+' '+next(iter(s))+' '+(next(iter(jn[x])) if len(jn[x])==1 else '-')+'\n')
    save('junction_reference.tsv','junction n_paths n_complete paths',[[k,len(v),sum(bool(tx[t].get('complete')) for t in v),','.join(v)] for k,v in sorted(desc.items())])

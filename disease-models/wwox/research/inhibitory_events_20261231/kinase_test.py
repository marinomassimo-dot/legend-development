"""Assignment sensitivity of estimates only. No raw mouse read allocation inferred."""
import sys,gzip
from pathlib import Path
from collections import defaultdict
from ordinals import save,rows,st
def run(folder):
    with gzip.open(next(folder.glob('Mus*cdna*.gz')),'rt')as f:
        d={};k=None
        for line in f:
            if line[0]=='>':
                k=line[1:].split()[0]if 'gene_symbol:Adk 'in line else None
                if k:d[k]=''
            elif k:d[k]+=line.strip()
    starts=[]
    for r in rows('kinase_id.tsv'):
        t=r['transcript'];s=d[t]
        j=int(r['start0'])+int(r['first_cds'].split('-')[1])-int(r['first_cds'].split('-')[0])+1
        for n in (31,75,100):
            v=[s[i:i+n]for i in range(len(s)-n+1)]
            ok=[i for i,w in enumerate(v)if not any(w in y for k,y in d.items()if k!=t)]
            starts.append([r['class'],n,len(d),j,len(v),len(ok),sum(i<j<i+n for i in ok)])
    save('kinase_windows.tsv','class width n_cdna join0 all unique_within_gene unique_spanning',starts)
    gm=st.geometric_mean
    x=defaultdict(list)
    for r in rows('kinase_tpm.tsv'):
        k=int('KO' in r['library'])
        x[r['model'],k].append(tuple(float(r[z])for z in ('S','L','other_CDS')))
    out=[]
    for name in sorted({k[0]for k in x}):
        def ratio(q,delta=0):return gm((s+delta*l)/((1-delta)*l) for s,l,o in q)
        ctl=x[name,0];ko=x[name,1]
        share=lambda q:st.mean([o/(l+s+o)for s,l,o in q])
        left=0.;right=.999
        for _ in range(60):
            mid=(left+right)/2
            if ratio(ko,mid)<ratio(ctl):left=mid
            else:right=mid
        for comp in sorted({k[0]for k in x if k[0].split('_')[0]==name.split('_')[0]}):
            out.append([name,comp,share(ctl),share(ko),ratio(ko)/ratio(x[comp,0]),right if name==comp else 'NA'])
    save('kinase_challenge.tsv','loss ctrl mean_other_ctrl_own mean_other_loss S_over_L fraction_L_reassigned',out)
if __name__=='__main__':run(Path(sys.argv[1]))

"""Prespecified GABBR1 local linkage and counterchecks. Positive evidence at one locus only."""
from isoanchors import values,refs,group,summary,ratios
from choices import calc,rows
from ordinals import save
from pathlib import Path
import sys,hashlib
def run(folder):
    panel=set(x.split()[0].split(':')[1]for x in (folder/'accepted.tsv').read_text().splitlines())
    assert len(panel)==19
    raw=[];audit=[];counts=[];share=[];eff=[]
    for r in rows('iso_libraries.tsv'):
        f=folder/(r['run']+'.accepted.counts')
        z=f.read_text().splitlines();a,n,b,_=z[0].split()
        assert a=='TOTAL' and [r['reads'],r['bases']]==[n,b]
        v={l.split()[0].split(':')[1]:list(map(int,l.split()[1:]))for l in z[1:]}
        assert set(v)==panel and len(z)==20 and all(0<=h<=t and 0<=u<=t for t,h,u in v.values())
        raw.append(v)
        audit.append([r['run'],n,b,hashlib.sha256(f.read_bytes()).hexdigest()])
    for i,q in enumerate(('exact','Q20','forward_word')):
        d={k:[v[k][i]for v in raw]for k in sorted(panel)}
        for k,t in d.items():counts.append([q,k,*t])
        if i==2:continue
        d['AplusC']=[a+c for a,c in zip(d['spliceA'],d['spliceC'])]
        for code in ('common','Bcds','Butr'):
            f=[code+str(j) for j in range(3)]
            d[code+'GM']=group(d,f)if all(min(d[k])>0 for k in f)else [0]*6
        v=refs(values(q))
        v.update({k:d[k] for k in d if k.startswith(('B','common'))})
        for label,j in d.items():
            for n,y in v.items():eff.append([q,label,n,*summary(ratios(j,y))])
        share.append([q,*calc(d['spliceC'],d['spliceA'])])
    save('link_audit.tsv','run reads bases count_sha256',audit)
    save('link_counts.tsv','quality site C1 C2 K1 K2 K3 K4',counts)
    save('link_folds.tsv','quality site ref C K fold omit_min omit_max K_higher_of8',eff)
    save('link_share.tsv','quality C_pct K_pct delta_pp omit_min omit_max K_higher_of8 tied',share)
if __name__=='__main__':run(Path(sys.argv[1]))

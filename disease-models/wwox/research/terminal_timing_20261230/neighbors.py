"""Empirical comparator for split sensitivity. All observed common donor/acceptor tags.
Each eligible branch versus the remaining measured alternatives at its boundary.
"""
from pathlib import Path
from statistics import median,mean
from collections import defaultdict
import hashlib,sys,math
from links import read,save
def run(p,s,o):
    d=Path(__file__).parent
    tags=[];group={}
    for t in read(d/'qc.tsv'):
        r=t['srr'];a=(p if t['run_order']=='1'else s)/(r+'.counts')
        assert hashlib.sha256(a.read_bytes()).hexdigest()==t['hash_counts']
        v={k:(int(x),int(y))for k,x,y,z in map(str.split,a.read_text().splitlines())if k.count(':')==4 and not k.startswith('Wwox:')}
        group[t['gsm']]=t['label'];tags.append((t['gsm'],t['run_order'],v))
    common=set.intersection(*(set(z[-1])for z in tags))
    donors=defaultdict(set)
    for k in sorted(common):
        g,ch,a,b,strand=k.split(':')
        for side,pos in zip(['D','A'],(a,b)if strand=='+'else (b,a)):
            donors[g,ch,side,pos].add(k)
    x={(k,j):v for k,j,v in tags}
    rows=[]
    for site,joins in sorted(donors.items()):
        if len(joins)<2:continue
        for qual,name in enumerate(('n','high')):
            totals={key:sum(t[j][qual] for j in sorted(joins))for key,t in x.items()}
            if min(totals.values())<20:continue
            # Collapse exact binary complements but no cross-site pairs
            live=sorted(j for j in joins if any(t[j][qual]for t in x.values()))
            if len(live)<2:continue
            for j in live[:1] if len(live)==2 else live:
                frac=sum(t[j][qual]for t in x.values())/sum(totals.values())
                if min(frac,1-frac)<0.1:continue
                delta={};var={}
                for k in sorted(group):
                    a,b=[totals[k,r]for r in ('1','2')]
                    i,h=[x[k,r][j][qual]for r in ('1','2')]
                    f=(i+h)/(a+b)
                    delta[k]=100*(h/b-i/a)
                    var[k]=1e4*(a+b)**2/(a*b*(a+b-1))*f*(1-f)
                def avg(k):return mean(t for i,t in delta.items()if group[i]==k)
                v=math.sqrt(sum(var.values()))/5
                q=avg('P47T')-avg('WT')
                rows.append([*site,j,len(live),name,median(totals.values()),min(frac,1-frac),q,v,abs(q/v) if v else 'NA'])
    save(o/'neighbors.tsv','gene chrom side position branch paths quality median_support minor gap_pp sd abs_z',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))

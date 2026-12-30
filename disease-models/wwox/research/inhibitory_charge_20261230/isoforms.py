"""Analyze public aggregate counts with no sequence data in outputs.
python3 -B isoforms.py extract CACHE OUTPUT
python3 -B isoforms.py replay OUTPUT OUTPUT
"""
from itertools import combinations
from pathlib import Path
from statistics import mean,geometric_mean
from collections import defaultdict
import csv,sys,math,hashlib
source=Path(__file__).resolve().parents[1]/'evoked_recovery_20261229'
def read(p):
    with open(p) as f:return list(csv.DictReader(f,delimiter='\t'))
files=sorted(read(source/'PRJNA657175.tsv'),key=lambda a:a['run_accession'])
ids=[a['run_accession'] for a in files]
assert ['KO/WWOX' in x['sample_title'] for x in files]==[False]*2+[True]*4
def emit(p,head,data):
    with open(p,'w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(head.split())
        for row in data:w.writerow([format(r,'.8g') if isinstance(r,float) else ('NA' if r is None else r) for r in row])
def extract(d,out):
    summaries=[];t=[]
    for f,acc in zip(files,ids):
        path=d/(acc+'.accepted.counts')
        z=list(csv.reader(path.open(),delimiter='\t'))
        assert z[0][:3]==['TOTAL',f['read_count'],f['base_count']]
        summaries.append([acc,'KO' if 'KO/WWOX' in f['sample_title'] else 'control',*z[0][1:],hashlib.sha256(path.read_bytes()).hexdigest()])
        for name,x,q,s in z[1:]:
            assert int(q)<=int(x)
            if ':' not in name or name.split(':')[0] in ('NPTN','ATP2B3','GABRG2','SLC12A5','SLC12A2','KCNC1','ATP2B2'):
                t.append([acc,name,x,q,s])
    emit(out/'libraries.tsv','library group reads bases ambiguous sha256_count_file',summaries)
    emit(out/'counts.tsv','library key total q20 forward',t)
def contrast(z,fold=False):
    if any(v is None or (v<=0 and fold) for v in z):return [None]*6
    def f(a,b):
        if fold:return sum(math.log(z[i]) for i in b)/len(b)-sum(math.log(z[i]) for i in a)/len(a)
        return mean(z[i] for i in b)-mean(z[i] for i in a)
    a,b={0,1},{2,3,4,5}
    est=f(a,b)
    alt=[f(a-{i},b-{i})for i in range(6)]
    tail=sum(abs(f(set(c),set(range(6))-set(c)))>=abs(est)-1e-10 for c in combinations(range(6),2))
    mu=geometric_mean if fold else mean
    ef=math.exp if fold else lambda x:x
    return [mu(z[:2]),mu(z[2:]),ef(est),ef(min(alt)),ef(max(alt)),tail]
def replay(d,out):
    n=[int(r['reads']) for r in read(d/'libraries.tsv')]
    assert n==[int(f['read_count']) for f in files]
    m=read(d/'counts.tsv')
    events=defaultdict(dict)
    for r in read(d/'exon_map.tsv'):
        assert int(r['reciprocal'])==1 and int(r['tags'])==12
        events[r['gene']][r['side']]=r['site']
    assert len(events)==3 and all(len(e)==3 for e in events.values())
    sums=[];singles=[];table=[];details=[];tails=[]
    for v in ('total','q20','reverse'):
        a=defaultdict(dict)
        for r in m:
            if v=='reverse':
                if r['forward']=='NA':continue
                k=int(r['total'])-int(r['forward'])
            else:k=int(r[v])
            a[r['key']][r['library']]=k
        def cells(g):
            if ":" not in g and g in a:return [a[g].get(i,0) for i in ids]
            assert len(a[g])==6,g
            return [a[g][i] for i in ids]
        for g,ev in events.items():
            l,r,s=[cells(ev[w]) for w in ['left','right','skip']]
            inc=[(x+y)/2 for x,y in zip(l,r)]
            for j,i in enumerate(ids):singles.append([g,v,i,l[j],r[j],s[j],inc[j],inc[j]/(inc[j]+s[j]) if inc[j]+s[j] else None])
            for side,u in [('left',l),('right',r),('average',inc)]:
                psi=[100*x/(x+y) if x+y else None for x,y in zip(u,s)]
                sums.append([g,v,side,*contrast(psi),sum(u[:2]),sum(u[2:]),sum(s[:2]),sum(s[2:]),min(x+y for x,y in zip(u,s))])
            for side,u in [('left',l),('right',r),('skip',s),('average',inc)]:
                tails.append([g,v,side,*contrast([x*1e6/y for x,y in zip(u,n)],True)])
        for k in sorted(a):
            if k.split(':')[0] in ('SLC12A5','SLC12A2','NPTN','ATP2B3','GABRG2') and ':' in k:
                z=cells(k)
                if sum(z)>0:details.append([v,k,*z,*contrast([x*1e6/y for x,y in zip(z,n)],True)])
        if v=='reverse':continue
        ref={'million_reads':[i/1e6 for i in n]}
        for t,genes in {'syn':'SYN1 SNAP25 SYT1 MAP2','excit':'SLC17A7 CAMK2A SATB2','house':'ACTB HPRT1 TBP GUSB RPLP0 PPIA','GABA':'GAD1 GAD2 SLC32A1','neuroplastin':'NPTN','NKCC1':'SLC12A2','PMCA2':'ATP2B2'}.items():
            ref[t]=[geometric_mean(z) if min(z)>0 else None for z in zip(*[cells(g) for g in genes.split()])]
        for g in sorted(k for k in a if ':' not in k):
            for lab,den in ref.items():
                z=[a[g].get(i,0)/r if r else None for i,r in zip(ids,den)]
                table.append([v,g,lab,*contrast(z,True)])
    emit(out/'events.tsv','gene subset side ctrl_pct ko_pct delta_pp omit_low omit_high absolute_tail_of_15 ctrl_in ko_in ctrl_skip ko_skip min_support',sums)
    emit(out/'event_counts.tsv','gene subset library left right skip average share',singles)
    head='ctrl ko ratio omit_low omit_high absolute_log_tail_of_15'
    emit(out/'event_rpm.tsv','gene subset side '+head,tails)
    emit(out/'local.tsv','subset site '+' '.join(ids)+' '+head,details)
    emit(out/'relative.tsv','subset gene reference '+head,table)
if __name__=='__main__':
    mode=sys.argv[1]
    d,out=map(Path,sys.argv[2:])
    if mode=='extract':extract(d,out);d=out
    else:assert mode=='replay'
    replay(d,out)

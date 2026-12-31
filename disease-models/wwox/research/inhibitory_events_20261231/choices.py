"""Re-use signed junction counts. NA if either alternative lacks a covered library."""
from pathlib import Path
import csv,statistics as st,sys,hashlib
out=Path(__file__).resolve().parent
ic=out.parent/'inhibitory_charge_20261230'
def rows(f):
    with open(f) as stream:yield from csv.DictReader(stream,delimiter='\t')
def calc(u,v):
    a=[100*x/(x+y) if x+y else None for x,y in zip(u,v)]
    if None in a:return ['NA']*7
    omit=[st.mean([x for i,x in enumerate(a[2:],2) if i!=k])-st.mean([x for i,x in enumerate(a[:2]) if i!=k]) for k in range(6)]
    return [f'{x:.5f}' for x in [st.mean(a[:2]),st.mean(a[2:]),st.mean(a[2:])-st.mean(a[:2]),min(omit),max(omit),sum(x>y for x in a[2:] for y in a[:2]),sum(x==y for x in a[2:] for y in a[:2])]]
def emit(w,name,q,u,v):
    w.writerow([name,q,*u,*v,*calc(u,v)])
def header(w):
    w.writerow(['contrast','quality',*[f'{g}_{i}' for g in ('selected','alternative') for i in ['C1','C2','K1','K2','K3','K4']],'C_pct','K_pct','diff_pp','lo_omit','hi_omit','higher_of8','tied_of8'])
def reuse(d):
    data={}
    for l in rows(out.parent/'evoked_recovery_20261229'/'junction_sites.tsv'):
        if l['site'].startswith('ADORA1:') and l['panel']=='accepted':data[l['site'],l['quality']]=[int(l[c]) for c in ('C1','C2','K1','K2','K3','K4')]
    for j,l in enumerate(rows(ic/'libraries.tsv')):
        assert l['library']=='SRR1245354'+str(j)
        p=d/(l['library']+'.accepted.counts')
        assert hashlib.sha256(p.read_bytes()).hexdigest()==l['sha256_count_file']
        for t in p.read_text().splitlines():
            if t.startswith('SNAP25:'):
                name,v,q,_=t.split()
                for metric,y in [('exact',v),('Q20',q)]:data.setdefault((name,metric),[]).append(int(y))
    with open('choices.tsv','w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        header(w)
        for q in ('exact','Q20'):
            def get(x):
                a,=[v for (k,i),v in data.items() if k.startswith(x+':') and q==i]
                assert len(a)==6
                return a
            emit(w,'ADORA1_long',q,get('ADORA1:1:203129182:203165261'),get('ADORA1:1:203129182:203165056'))
            emit(w,'SNAP25_distal_entry',q,get('SNAP25:20:10284772:10293161'),get('SNAP25:20:10284772:10292882'))
            emit(w,'SNAP25_distal_exit',q,get('SNAP25:20:10293278:10296925'),get('SNAP25:20:10292999:10296925'))
if __name__=='__main__':reuse(Path(sys.argv[1]))

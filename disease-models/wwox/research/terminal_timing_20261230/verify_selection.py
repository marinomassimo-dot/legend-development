"""Small independent check of group weights, minimum absolute rank and repeated signs."""
import itertools as it, csv,math
from pathlib import Path
from statistics import mean
d=Path(__file__).resolve().parent
def records(x):
 return list(csv.DictReader((d/(x+'.tsv')).open(),delimiter='\t'))
obs=records('observed')
order=['Gabrg2','Snap25']
for q in ('n','high'):
 for cut in ['all','omit_F4']+['omit_GSM66368'+str(i) for i in range(74,84) if i!=78]:
    meta={x['gsm']:(x['label'],x['sex'])for x in obs if x['gsm']!=(cut.split('_')[-1] if cut!='omit_F4'else 'GSM6636878')}
    sets=[{k for k,t in meta.items()if t[1]==s}for s in ('M','F')]
    ctrl={k for k,t in meta.items()if t[0]=='WT'}
    eligible=[set(x)for x in it.combinations(meta,len(ctrl)) if len(sets[0]&set(x))==len(sets[0]&ctrl)]
    actual=eligible.index(ctrl)
    scores=[]
    data={}
    for gene in order+['Atp2b2','Atp6v0a1','Nptn']:
        z=[]
        for r in ['1','2']:
            f={}
            for k in meta:
                v={t['role']:int(t[q]) for t in obs if t['gsm']==k and t['gene']==gene and t['run_order']==r}
                f[k]=v['enter']/sum(v.get(a,0)for a in ['enter','skip','short_entry','alt_enter'])
                data[gene,k,r]=f[k]
            vals=[mean(mean(f[i]for i in g-c)-mean(f[i]for i in g&c)for g in sets)for c in eligible]
            sd=math.sqrt(mean(x*x for x in vals))
            z.append([x/sd for x in vals])
        scores.append([0 if x*y<=0 else min(abs(x),abs(y))for x,y in zip(*z)])
    best=[sorted(t)[-2]for t in zip(*scores)]
    fixed=[min(x,y)for x,y in zip(*scores[:2])]
    row=next(x for x in records('choice_pair') if (x['labels'],x['quality'])==(cut,q))
    assert abs(float(row['pair_score'])-fixed[actual])<1e-6
    assert int(row['fixed_count'])==sum(x>=fixed[actual]-1e-10 for x in fixed)
    assert int(row['any_pair_count'])==sum(x>=fixed[actual]-1e-10 for x in best)
    n=0
    for g in sets:
        for i,j in it.product(g-ctrl,g&ctrl):
            n+=int(all(data['Gabrg2',i,r]>data['Gabrg2',j,r] and data['Snap25',i,r]<data['Snap25',j,r] for r in ('1','2')))
    row=next(x for x in records('coincidence') if (x['labels'],x['quality'],x['sex'],x['criterion'])==(cut,q,'all','repeat'))
    assert int(row['both'])==n
print('22 omission and quality settings passed from direct site observations with arms reconstructed from controls')

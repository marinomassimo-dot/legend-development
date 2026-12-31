"""Sensitivity with fixed support, full series envelopes and independent denominators."""
import csv, sys, itertools
from pathlib import Path
from collections import defaultdict, Counter
from paired_run import grid, root
def read(p):
    with open(p) as f:return list(csv.DictReader(f,delimiter='\t'))
def save(filename, rows):
    with open(filename,'w') as f:
        w=csv.DictWriter(f, fieldnames=rows[0],delimiter='\t',lineterminator='\n');w.writeheader()
        for row in rows:w.writerow({k:f'{v:.10g}' if isinstance(v,float) else ('NA' if v is None else v) for k,v in row.items()})
def bounds(rows):
    a=min(r['delta']-3*r['se'] for r in rows)
    b=max(r['delta']+3*r['se'] for r in rows)
    return a,b
def process(work,stage,trials,seed):
    held={(int(r['pool']),int(r['rate']),int(r['gap']),int(r['clock'])//2) for r in read(root.parent/'vesicle_modes/retention_cases.tsv') if r['preserve']=='0' and r['bouts']=='16' and r['pass']=='1'}
    assert len(held)==5
    output=[]
    for i,setting in enumerate(grid(stage)):
        path=work/'runs'/f'{stage}_{trials}_{seed}_{i}.tsv'
        data=read(path);assert len(data)==448
        for r in data:
            for k in r:
                if k!='series':r[k]=float(r[k])
            assert tuple(r[k] for k in 'pool rate gap bg lag sep'.split())==setting
            assert abs(r['fresh']+r['reused']-r['fusions'])<1e-7
            if r['bin']<10:assert r['fusions']<=r['requests']+1e-7 and -1e-8<=r['base']<=r['fusions']+1e-7
        assert len(set((r['series'],r['bin'],r['action'],r['clock'],r['cls']) for r in data))==448
        for k in (0,1):
            row=dict(zip('pool rate gap bg lag sep'.split(),setting))
            row.update(clock=k,held=int((*setting[:3],k) in held))
            both=[r for r in data if r['clock']==k]
            driven=[r for r in both if r['bin']<8]
            row.update(work=min(r['fusions'] for r in driven),floor=min(r['base'] for r in driven))
            row['eligible']=int(row['work']>=.98 and row['floor']>=.1)
            for cls,name in enumerate('IE'):
                for j,win in enumerate(['first','four','eight','last','trains','spont','probe','gross','empty','common','alternate']):
                    bins=[(0,1),(2,3),(4,5),(6,7),range(8),[8],[9],[10],[11],[12],[13]][j]
                    g=[r for r in both if r['cls']==cls and r['bin'] in bins];assert len(g)==len(bins)*8
                    row[name+win+'Lo'],row[name+win+'Hi']=bounds(g)
                    if cls==0 and win in ('last','probe','spont'):
                        row['load_'+win]=sum(r['reused'] for r in g)/len(g)
                        row['blocked_'+win]=sum(r['lag_blocked'] for r in g)/len(g)
            row['Iok']=int(row['IlastLo']>=.02)
            for cut,title in [(0,'strict'),(.005,'tol')]:
                row[title]=int(row['eligible'] and row['Iok'] and row['EtrainsHi']<=cut)
                row[title+'_probe']=int(row[title] and all(row['I'+var+'Lo']>=.02 and row['E'+var+'Hi']<=cut for var in ['probe','common','alternate']))
                row[title+'_all']=int(row[title+'_probe'] and row['bg']>0 and row['EspontHi']<=cut*row['bg'])
            output.append(row)
    save('contrast_'+stage+'.tsv',output)
    group=defaultdict(list)
    for r in output:group[r['sep'],r['lag'],r['bg'],r['held']].append(r)
    counts=[]
    for key,v in group.items():
        a=dict(zip(['sep','lag','bg','held'],key));a['n']=len(v)
        for k in 'eligible Iok strict tol strict_probe tol_probe strict_all tol_all'.split():
            a[k]=sum(r[k] for r in v) if key[2] or not k.endswith('_all') else 'NA'
        counts.append(a)
    save('counts_'+stage+'.tsv',counts)
if __name__=='__main__':process(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))

"""Sensitivity of the redox crossover and of the interpretation of more Glul RNA."""
from reserve import *
d=np.genfromtxt(P/'peaks.tsv',names=True,delimiter='\t')
z=np.genfromtxt(P/'demand.tsv',names=True,delimiter='\t')
i=z['row'].astype(int)
assert np.all(i==np.where(np.isfinite(d['fix']))[0])
with (P/'burden.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow('contrast feasible below_2.5 below_3 below_3.5 lower equal higher median_delta_vs_fix'.split())
 for label in ['fix','fix_low']+list(z.dtype.names[1:]):
    v=d[label][i] if label in d.dtype.names else z[label]
    dv=(v-d['fix'][i])[np.isfinite(v)]
    w.writerow([label,len(dv),*[sum(v<=a+1e-6) for a in [2.5,3,3.5]],sum(dv< -1e-6),sum(abs(dv)<=1e-6),sum(dv>1e-6),round(np.median(dv),6) if len(dv) else 'NA'])
with (P/'boundary.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow('first reference joint first_lower tied first_higher med_delta peak_limit max_reference_only first_only_at_limit'.split())
 for first,second,table in [('fix','fix_pyr',d),('flex','flex_pyr',d),('glucose_matched_ala','glucose_matched_pyr',z)]:
    u=table[first];v=table[second]
    ok=np.isfinite(u)&np.isfinite(v)
    diff=u[ok]-v[ok]
    values=np.arange(150,401)/100
    def counts(a):return sum((u>a+1e-6)&(v<=a+1e-6)),sum((u<=a+1e-6)&(v>a+1e-6))
    peak=max(values,key=lambda a:counts(a)[0])
    w.writerow([first,second,len(diff),sum(diff< -1e-6),sum(abs(diff)<=1e-6),sum(diff>1e-6),round(np.median(diff),6),peak,*counts(peak)])
with (P/'cross.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow('context n_control n_loss Glul Glud1 Glul_over_Glud1 omit_min omit_max'.split())
 samples=list(csv.DictReader((P.parent/'astro_carbon/samples.tsv').open(),delimiter='\t'))
 for row in csv.DictReader((P.parent/'astro_carbon/ratios.tsv').open(),delimiter='\t'):
    if row['readout']!='Glul': continue
    tag=row['model'];n=int(row['ref_n']);m=int(row['loss_n'])
    g,h=[{r['label']:float(r['expression']) for r in samples if r['model']==tag and r['gene']==gene} for gene in ['Glul','Glud1']]
    assert list(g)==list(h) and len(g)==n+m
    x=np.array(list(g.values()));y=np.array(list(h.values()))
    ratio=lambda z:np.mean(z[n:])/np.mean(z[:n])
    assert abs(ratio(x)-float(row['ratio']))<1e-5
    a=x/y
    leave=[np.mean(np.delete(a[n:],j))/np.mean(a[:n]) for j in range(m)]+[np.mean(a[n:])/np.mean(np.delete(a[:n],j)) for j in range(n)]
    w.writerow([tag,n,m,*np.round([ratio(x),ratio(y),ratio(a),min(leave),max(leave)],5)])

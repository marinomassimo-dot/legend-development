"""Last adversarial audit. Explicit transfers only, no score or new units."""
from choices import rows
from ordinals import save
from math import isclose
obs=[]
for r in rows('plant_summary.tsv'):
    if (r['window'],r['rise'],r['amp'],r['readout'],r['occupancy'])!=('gap','0.55','8','pos','0.25'):continue
    a=float(r['mean']);b=float(r['if_first_control'])
    obs.append(['plant_'+r['mode'],'net_calls_per_sweep',a,b,a-b])
p=[r for r in rows('relay_paths.tsv') if r['in_pair']!='85586']
for keys in [('in_pair','out_pair'),('out_pair',),('slice',)]:
    units={tuple(r[k]for k in keys)for r in p}
    edge={tuple(r[k]for k in keys)for r in p if r['direct_type']=='in'}
    obs.append(['relay_'+'_'.join(keys),'any_direct_vs_total',len(edge),len(units),len(units-edge)])
for zone in ('hip_S','hip_N','ctx_S','hip_global'):
    fr={r['key']:float(r['fold'])for r in rows('kinase_ref.tsv')if r['reference']=='glut'and r['model']==zone}
    obs.append(['kinase_'+zone,'short_vs_total_relative_to_glut',fr['S'],fr['ADK'],fr['S']/fr['ADK']])
for typ in ('reference','shift'):
    r=[k for k in rows('tonic.tsv') if k['curve']==typ and float(k['pulse'])==1]
    for i,x in enumerate(r):
        for y in r[i+1:]:
            a=float(y['ratio'])/float(x['ratio'])
            b=float(y['next'])/float(x['next'])
            assert isclose(a/b,float(x['first'])/float(y['first']),rel_tol=1e-6)
    d=[(float(y['ratio'])>float(x['ratio']),float(y['next'])<float(x['next']))for i,x in enumerate(r)for y in r[i+1:]]
    obs.append(['tonic_'+typ,'higher_ratio_and_lower_next_vs_all',sum(a and b for a,b in d),len(d),sum(not (a and b) for a,b in d)])
assert len(obs)==11
save('decision_test.tsv','check definition first second contrast_or_remaining',obs)

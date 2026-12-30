"""Cross-check household summaries and nested selection. Use LEGEND root as third argument."""
from pathlib import Path
from statistics import mean
import sys
from optical import read
from isoforms import read as table

def run(cache,out,root):
    sys.path.insert(0,str(root/'framework/scripts'))
    from loop4_checks import selection,baseline
    v=table(out/'late_units.tsv')
    u=table(out/'late_check.tsv')
    for r in u:
        assert int(r['main_n'])==int(r['suppl_n'])
        assert float(r['max_abs_sorted_gap_pp'])<1e-8
        g=r['group'];t=r['delay']
        z=next(i for i in v if i['group']==g and i['delay']==t and i['unit']=='mouse')
        mode='ratio_of_means_pct' if g=='GFP' and t!='0' else 'mean_pct'
        axes=(('mouse',int(z['n'])),)
        method=(t,g,mode)
        baseline('5f'+r['summary_cell'],float(z[mode]),float(r['reported_pct']),axes=axes,
                 reference_axes=(('mouse',int(r['main_n'])),),settings=method,
                 reference_settings=(r['delay'],r['group'],mode),atol=.00002)
    print('Eight reported summaries recovered under the indicated estimators')
    for panel,phases,obs in read(cache):
        if panel not in ('4b','4d'):continue
        miss='pre' if panel=='4b' else 'post'
        ids=[n for n in obs if miss in obs[n]]
        groups={r for r,c in ids}
        for phase in phases[1:]:
            if phase==miss:continue
            val={n:v[phase]-v['baseline'] for n,v in obs.items()}
            x=mean(val.values())
            y=mean(z for (r,c),z in val.items() if r in groups)
            z=mean(val[i] for i in ids)
            w=mean(mean(val[i] for i in ids if i[0]==r) for r in sorted(groups))
            res=selection(obs.keys(),ids,ids,before=x,group_only=y,restricted=z,after=w,neutral=0)
            print(panel,phase,res)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))

"""Post hoc influence analysis for cortical layers and other sources in corrected event calls."""
from pathlib import Path
import math,csv,sys
from collections import defaultdict, Counter
from interaction249 import dump
def calc(o):
    with open(o/'local258.tsv')as f:
        groups=defaultdict(dict)
        for r in csv.DictReader(f,delimiter='\t'):
            groups[r['age'],r['mouse']][r['subclass']]=Counter({k:int(r[k])for k in ('distinct','skip','include','partial','neither','flanked_skip','flanked_include')})
    out=[];leaves=[]
    for key,d in sorted(groups.items()):
        ex=[k for k in d if k.startswith('Excite')]
        total=sum(d.values(),Counter());n=sum((d[k]for k in ex),Counter());a=d['Astrocytes']
        remaining=total-n-a
        for tail in ('skip','include','flanked_skip','flanked_include','distinct'):
            assert a[tail]+n[tail]+remaining[tail]==total[tail]
            out.append([*key,tail,total[tail],a[tail],n[tail],remaining[tail],d.get('Macrophages',{}).get(tail,0),remaining[tail]/total[tail] if total[tail] else math.nan])
        def frac(s):return s['skip']/(s['skip']+s['include'])if s['skip']+s['include']else math.nan
        for t in sorted(ex):
            leaves.append([*key,t,d[t]['skip'],d[t]['include'],frac(d[t]),frac(n-d[t]),frac(a),frac(a)-frac(n-d[t])])
    dump(o/'sources258.tsv','age mouse criterion all astro excit other macrophage_subset fraction_other',out)
    dump(o/'layers258.tsv','age mouse subclass skip include own_fraction rest_exc_fraction astro_fraction astro_minus_rest',leaves)
if __name__=='__main__':calc(Path(sys.argv[1]))


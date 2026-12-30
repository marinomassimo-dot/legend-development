"""Sensitivity of optical recovery to missingness. No imputed outcomes. python3 selection.py CACHE OUT."""
import sys
from pathlib import Path
from statistics import mean
from optical import read
from isoforms import emit
def main(d,out):
    rows=[]
    for panel,phases,obs in read(d):
        if panel not in ('4b','4d'):continue
        miss='pre' if panel=='4b' else 'post'
        available={n for n in obs if miss in obs[n]}
        retained={r for r,c in available}
        for phase in phases[1:]:
            if phase==miss:continue
            val={n:v[phase]-v['baseline'] for n,v in obs.items()}
            a=list(val.values())
            b=[x for (r,c),x in val.items() if r in retained]
            c=[x for n,x in val.items() if n in available]
            rows.append([panel,miss,phase,len(a),len(b),len(c),mean(a),mean(b),mean(c),mean(b)-mean(a),mean(c)-mean(b),mean(c)-mean(a)])
    emit(out/'optical_selection.tsv','panel selection phase all group_only complete all_delta group_delta complete_delta group_shift within_shift total_shift',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))

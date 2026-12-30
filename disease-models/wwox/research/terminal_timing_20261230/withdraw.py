"""Sensitivity only. No library reassignment. No inference from preferential omission."""
from itertools import product
from statistics import mean
from pathlib import Path
import sys
from links import read,save
from mates import selection
def main(d):
    rows=read(d/'adult_by_label.tsv')
    sel=tuple(selection(d))
    group={r['gsm']:r['label'] for r in rows}
    keys=sorted(group)
    table={(r['quality'],r['gene'],r['order'],r['gsm']):100*int(r['includes'])/(int(r['includes'])+int(r['other'])) for r in rows}
    out=[];summary=[]
    for q,g,label in product(['n','high'],sorted(set(r['gene']for r in rows)),['all','omit_F4']):
        wt=[k for k in keys if group[k]=='WT' and (label=='all' or k!='GSM6636878')]
        ko=[k for k in keys if group[k]=='P47T']
        z={}
        for u,v in product(wt,ko):
            def delta(o):
                return mean(table[q,g,o,k]for k in ko if k!=v)-mean(table[q,g,o,k]for k in wt if k!=u)
            a,b,c=map(delta,('1','2','sum'))
            z[u,v]=(a,b,c,b-a)
            out.append([q,g,label,u,v,int((u,v)==sel),*z[u,v]])
        gap=[t[3]for t in z.values()]
        summary.append([q,g,label,len(z),sum(t[0]<0<t[1]for t in z.values()),sum(t[1]<0<t[0]for t in z.values()),
                        min(gap),max(gap),*z[sel]])
    save(d/'omit_pairs.tsv','quality gene labels wt_omitted p47t_omitted selected first_pp second_pp sum_pp gap_pp',out)
    save(d/'omit_stats.tsv','quality gene labels pairs minus_to_plus plus_to_minus min_gap max_gap selected_first selected_second selected_sum selected_gap',summary)
if __name__=='__main__':main(Path(sys.argv[1]))

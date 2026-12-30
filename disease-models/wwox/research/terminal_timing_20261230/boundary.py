"""Recalculate the comparisons by endpoint identity. No adult.py import.
Known additional competitors, such as a 172-only exit, are reported separately.
"""
import sys
from pathlib import Path
from statistics import mean
from links import read,save
from collections import defaultdict
def run(d,o):
    bp={}
    for t in read(d/'panel.tsv'):
        g,ch,a,b,strand=t['label'].split(':')
        bp[g,t['role']]=(a,b)if strand=='+'else(b,a)
    data=read(d/'observed.tsv')
    key={(r['gene'],r['metric'],r['order'],r['quality']):r for r in read(d/'adult.tsv')}
    rows=[]
    for (g,end),pair in bp.items():
        if end not in ('enter','leave'):continue
        side=int(end=='leave')
        possible=sorted(k for (h,k),p in bp.items()if h==g and k!=end and p[side]==pair[side])
        de=[k for k in possible if k not in ('alt1','alt2','other','short_exit')]
        omitted=sorted(set(possible)-set(de))
        assert de
        for seq in ('1','2','sum'):
            for q in ('n','high'):
                nums=defaultdict(int);den=defaultdict(int)
                for r in data:
                    if r['gene']!=g or seq not in ('sum',r['run_order']):continue
                    k=r['label'],r['gsm']
                    if r['role']==end:nums[k]+=int(r[q])
                    if r['role']==end or r['role']in de:den[k]+=int(r[q])
                assert len(den)==10 and min(den.values())>0
                a,b=(mean(100*nums[k]/den[k]for k in den if k[0]==h)for h in ('WT','P47T'))
                ref=key[g,end,seq,q]
                assert max(abs(a-float(ref['WT'])),abs(b-float(ref['P47T'])))<1e-5
                rows.append([g,end,pair[side],','.join(de),','.join(omitted)or '-',seq,q,a,b,b-a])
    save(o/'boundary.tsv','gene metric position included_competitors other_primary_competitors order quality WT P47T change',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))

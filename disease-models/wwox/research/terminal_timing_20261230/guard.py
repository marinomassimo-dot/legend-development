"""Discordant Wwox RNA marker. Exclude the library pair without relabelling.
No per-read tests and no treatment of technical acquisitions as biological ones.
"""
from pathlib import Path
from statistics import mean
from links import read,save
from itertools import combinations
from collections import defaultdict
import sys
def run(d,o):
 qc=read(d/'qc.tsv')
 flags=[r['gsm']for r in qc if r['run_order']=='2'and int(r['WT_high'])and int(r['mutant_high'])]
 assert flags==['GSM6636878']
 primary=[r for r in qc if r['run_order']=='1']
 tagged=[r for r in qc if r['run_order']=='2']
 assert len(primary)==len(tagged)==10
 assert all(int(r['WT_high' if r['label']=='WT'else 'mutant_high'])>0 for r in tagged)
 label={r['gsm']:r['label']for r in primary}
 sex={r['gsm']:r['sex']for r in primary}
 data=read(d/'adult_by_label.tsv')
 out=[]
 for typ in ['n','high']:
    for order in ['1','2','sum']:
        for g in sorted(set(x['gene']for x in data)):
            obs=[x for x in data if x['gene']==g and x['order']==order and x['quality']==typ]
            ratios={x['gsm']:100*int(x['includes'])/(int(x['includes'])+int(x['other']))for x in obs}
            assert sorted(label)==sorted(ratios)
            ctrl=[k for k in ratios if k not in flags and label[k]=='WT']
            ko=[k for k in ratios if label[k]=='P47T']
            def delta(c,k):
                return mean(ratios[i]for i in k)-mean(ratios[i]for i in c)
            loss=delta(ctrl,ko)
            drop=[delta([i for i in ctrl if i!=j],[i for i in ko if i!=j]) for j in ctrl+ko]
            by=[delta([i for i in ctrl if sex[i]==s],[i for i in ko if sex[i]==s]) for s in ('M','F')]
            out.append([g,order,typ,len(ctrl),len(ko),loss,min(drop),max(drop),*by,mean(by)])
 save(o/'exclude.tsv','gene order quality WT P47T change low high male female equal',out)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))

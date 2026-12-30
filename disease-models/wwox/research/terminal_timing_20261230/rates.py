"""Absolute junction rates per million R1 reads for prespecified marker panels.
These are marker densities in sequenced RNA and depend on number of informative junctions.
"""
from pathlib import Path
from statistics import geometric_mean as gm
from collections import defaultdict
from links import read,save
import sys
d,o=map(Path,sys.argv[1:])
qc=read(d/'qc.tsv');obs=read(d/'shared.tsv')
units={x['gsm']:x['label'] for x in qc}
out=[]
for run in ('1','2','sum'):
 covered=defaultdict(int)
 for u in qc:
    if run in (u['run_order'],'sum'):covered[u['gsm']]+=int(u['reads'])
 for quality in ('n','high'):
    ag=defaultdict(lambda:defaultdict(int))
    for t in obs:
        if run in (t['run_order'],'sum'):ag[t['gene']][t['gsm']]+=int(t[quality])
    for g in ('Gad1','Gad2','Slc32a1','Pvalb','Syt2','Kcnc1','Camk2a','Slc17a7','Gabrg2','Nptn','Snap25','Sst','Cck','Vip','Reln','Gabra1','Gabra2','Slc6a1','Aqp4','Gfap','Slc1a2','Aldh1l1','Slc12a5','Kcnj10'):
        if g not in ag:continue
        means=[]
        for omit in [None]+list(units):
            c=[gm(1e6*ag[g][k]/covered[k] for k,h in units.items() if h==arm and k!=omit) for arm in ('WT','P47T')]
            means.append([*c,c[1]/c[0]])
        out.append([run,quality,g,*means[0],min(t[2]for t in means[1:]),max(t[2]for t in means[1:]),means[1+list(units).index('GSM6636878')][2]])
save(o/'rates.tsv','order quality gene WT P47T fold low high no_flag',out)

"""Sensitivity summaries. One row per acquisition, no individual identifiers."""
from pathlib import Path
import sys
from links import read,save
from bedwindows import files
from statistics import median,mean
d=Path(sys.argv[1])
c=read(d/'chain.tsv');out=[]
for k in ('n','ten','patterns'):
 def fractions(sub):
    a=sum(int(x[k]) for x in c if x['label'] in sub and x['model']=='172+0')
    b=sum(int(x[k]) for x in c if x['label'] in sub and x['model']not in ('172+0','skip'))
    return (a,b,a/(a+b))
 for sub in [files]+[[i for i in files if i!=omit]for omit in files]:
    vals=[fractions([y])[2]for y in sub]
    out.append([k,next(iter(set(files)-set(sub)),'none'),*fractions(sub),mean(vals),median(vals),min(vals),max(vals)])
save(d/'phase_sensitivity.tsv','filter omit short tail share equal median low high',out)

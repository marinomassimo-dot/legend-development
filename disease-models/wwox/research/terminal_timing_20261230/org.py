"""Public GSE156243, same six libraries as inhibitory_charge_20261230. No pooled inference."""
from pathlib import Path
import sys
from statistics import mean
from links import read,save
d,o=map(Path,sys.argv[1:])
libs=read(d/'libraries.tsv')
dat=read(d/'counts.tsv')
def event(k):
 return {':'.join(x['key'].split(':')[:4]):x for x in dat if x['library']==k}
panel={
 'ATP2B2':('3','10329125:10338176','10336300:10338176','10329125:10336129','10332037:10336129','10338358:10340242'),
 'NPTN':('15','73592137:73633125','73597369:73633125','73592137:73597022'),
 'GABRG2':('5','162149313:162153093','162149313:162151730','162151753:162153093')}
assert len(libs)==6
rows=[];summary=[]
for gene,(chrom,*ids)in panel.items():
 for filt in ['total','q20']:
    vals=[]
    for t in libs:
        k=t['library'];a=event(k)
        v=[int(a[':'.join([gene,chrom,s])][filt])for s in ids]
        skip,enter,exit=v[:3]
        shares=[r/(r+skip)for r in v[1:4]]
        rates=[r*1e6/int(t['reads'])for r in v]
        obs=[*shares,*rates]
        rows.append([gene,filt,k,t['group'],*v,*(['NA']*(5-len(v))),*shares,*(['NA']*(3-len(shares)))])
        vals.append((t['group'],obs))
    for j,item in enumerate(['enter_share','exit_share']+(['inner_share']if len(v)>3 else [])+['rpm_skip','rpm_enter','rpm_exit']+(['rpm_inner','rpm_up']if len(v)>3 else [])):
        def means(drop):
            return [mean(v[j]for i,(a,v) in enumerate(vals)if a==arm and i!=drop)for arm in ('control','KO')]
        u,w=means(None)
        omit=[q-p for p,q in (means(i) for i in range(len(vals)))]
        summary.append([gene,filt,item,u,w,w-u,min(omit),max(omit)])
save(o/'org.tsv','gene subset library arm skip enter exit inner up enter_share exit_share inner_share',rows)
save(o/'org_summary.tsv','gene subset metric ctrl loss delta drop_low drop_high',summary)
from itertools import combinations
out=[]
for filt in ('total','q20'):
 a=[r for r in rows if r[1]==filt and r[0]=='ATP2B2']
 for j,key in ((5,'enter'),(6,'direct_exit'),(7,'inner')):
    for den in ('skip_plus','upstream'):
        v=[r[j]/(r[j]+r[4] if den=='skip_plus' else r[8]) for r in a]
        dl=[mean(v[i]for i in range(6)if i not in s)-mean(v[i]for i in s)for s in combinations(range(6),2)]
        out.append([filt,key,den,dl[0],sum(d>=dl[0]-1e-10 for d in dl),sum(abs(d)>=abs(dl[0])-1e-10 for d in dl),len(dl)])
save(o/'org_assignments.tsv','subset path reference change upper absolute all',out)

"""Exploratory paired-denominator check. Same source material as V1–V12, no new biological units."""
import csv,math
from statistics import geometric_mean as gm
def rows(s):return list(csv.DictReader(open(s+'.tsv'),delimiter='\t'))
p=rows('input_panel')
z=['SLC6A1','SLC6A11','ABAT','SLC32A1','GAD1','GAD2','SLC1A1']
def analyze(w,label,v,d):
    for g in z[1:]:
        def fold(use):
            obs=[[v['SLC6A1'][i]/v[g][i] for i in use if d[i]==a] for a in (True,False)]
            return gm(obs[0])/gm(obs[1])
        idx=range(len(d))
        fields=['NA']*3
        if min(v[g]+v['SLC6A1'])>0:
            drop=[fold([j for j in idx if j!=i]) for i in idx] if min(sum(d),len(d)-sum(d))>1 else []
            fields=[round(fold(idx),5)]+([round(min(drop),5),round(max(drop),5)] if drop else ['NA','NA'])
        w.writerow([label,sum(d),len(d)-sum(d),'SLC6A1',g,*fields])
with open('salvage.tsv','w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('context KO WT target reference ratio low high'.split())
    for mod in dict.fromkeys(r['model'] for r in p):
        a=[r for r in p if r['model']==mod]
        analyze(w,mod,{g:[float(r[g]) for r in a] for g in z},[r['group']=='KO' for r in a])
    for method in ('all','Q20'):
        a={r['gene']:[int(r['SRR1245354'+str(i)]) for i in range(6)] for r in rows('reads') if r['screen']==method and r['panel']=='accepted'}
        analyze(w,'organoid_junction_'+method,a,[False]*2+[True]*4)
    for context in ('marker','state','Gad1','strict','PV'):
        a={r['gene']:[float(r[q+'_std_CPM']) for q in ('WT','KO')] for r in rows('nuclei') if r['selection']==context}
        if all(g in a for g in z):analyze(w,'P17_common_'+context,a,[False,True])

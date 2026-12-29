"""Summarize mouse Slc4a4 skip versus complete inclusion and missing-path envelopes.
Pair age, region, mouse within the public study. Each input is a verified aggregate from junction258.py.
"""
from pathlib import Path
import math,csv,sys
from itertools import product
from collections import defaultdict,Counter
from interaction249 import dump
def safe(x,y):return x/y if y else math.nan
def collate(src,o,region='VIS',cycle=258):
    body=[];c=defaultdict(Counter)
    region_name={'VIS':'VisCortex','HIPP':'Hippocampus'}[region]
    for age,mice in [('P14',['M5','M6']),('P21',['M1','M5'])]:
        for m in mice:
            f=src/(f'{age}_SC_{m}_{region}.summary.tsv')
            with open(f)as g:
                it=csv.DictReader(g,delimiter='\t');names=it.fieldnames
                for a in it:
                    assert (a['age'],a['mouse'],a['region'])==(age,m,region_name)
                    b=Counter({k:int(a[k]) for k in names[5:]})
                    assert b['reads']==sum(b['reads_'+k]for k in ('skip','include','partial','neither'))
                    assert b['distinct']==sum(b[k]for k in ('skip','include','partial','neither','conflict'))
                    t=a['subclass']
                    if a['class']=='ExciteNeuron' and region=='VIS':t='ExciteCx'
                    elif t=='Astrocytes':t='Astro'
                    elif t=='InhibNeuron':t='Inhib'
                    body.append(list(a.values()))
                    c[age,m,t].update(b)
    labels=['ExciteCx'] if region=='VIS'else ['ExciteCA','ExciteDG']
    output=[];test=[]
    with open(Path(__file__).with_name('lr258.tsv'))as f:
        lr={(a['age'],a['animal'],a['class']):a for a in csv.DictReader(f,delimiter='\t')if a['region']==region_name}
    for (age,m,t),k in sorted(c.items()):
        if t not in labels+['Astro','Inhib']:continue
        obs=k['skip']+k['include'];ss=k['flanked_skip']+k['flanked_include']
        q=lr[age,m,t]
        output.append([age,m,t,k['distinct'],obs,safe(obs,k['distinct']),k['skip'],safe(k['skip'],obs),ss,k['flanked_skip'],safe(k['flanked_skip'],ss),safe(k['skip'],k['distinct']),1-safe(k['include'],k['distinct']),q['C_over_BC'],q['C_over_all']])
        if t=='Astro':continue
        a=c[age,m,'Astro']
        for setting in ('complete','flanked','partial','allreads'):
            def cnt(z):
                if setting=='flanked':return z['flanked_skip'],z['flanked_include']
                if setting=='partial':return z['skip'],z['include']+z['partial']
                if setting=='allreads':return z['reads_skip'],z['reads_include']
                return z['skip'],z['include']
            sa,ia=cnt(a);sb,ib=cnt(k)
            q=safe(sa*ib,sb*ia)
            test.append([age,m,t,setting,sa,ia,sb,ib,safe(sa,sa+ia)-safe(sb,sb+ib),q,1000*math.log(q)/3956 if q>0 else math.nan])
    dump(o/f'local{cycle}.tsv',' '.join(names),body)
    dump(o/f'decisive{cycle}.tsv','age mouse lineage total informative coverage skip fraction flanked flanked_skip flanked_fraction lower upper matrix_C_BC matrix_C_all',output)
    dump(o/f'odds{cycle}.tsv','age mouse comparator restriction astro_skip astro_include other_skip other_include fraction_difference observed_OR required_inverse_length_gap_per_kb',test)
if __name__=='__main__':collate(Path(sys.argv[1]),Path(sys.argv[2]),*sys.argv[3:])


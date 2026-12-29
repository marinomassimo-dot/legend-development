"""Aggregate cross-checks and contrast robustness for matched hippocampal libraries."""
from pathlib import Path
import math,csv,sys
from collections import defaultdict,Counter
from interaction249 import dump
from aggregate258 import collate
def table(path):
    with open(path)as f:
        yield from csv.DictReader(f,delimiter='\t')
def ratio(a,b):return a/b if b else math.nan
def main(src,o):
    collate(src,o,'HIPP',259)
    allcells=[];allends=[];checks=[];info={}
    ckey='age mouse region class subclass'
    for name in sorted(src.glob('*_HIPP.summary.tsv')):
        base=name.name.split('.')[0]
        cell=list(table(src/(base+'.cells.tsv')))
        end=list(table(src/(base+'.ends.tsv')))
        low=defaultdict(Counter)
        for row in end:
            allends.append(list(row.values()))
            x=tuple(row[k]for k in ckey.split());low[x].update({k:int(n)for k,n in list(row.items())[6:]})
        for row in table(name):
            x=tuple(row[k]for k in ckey.split())
            for key in ('skip','include','partial','neither','conflict','flanked_skip','flanked_include'):
                assert int(row[key])==low[x][key]
        for row in cell:
            allcells.append(list(row.values()))
            x=tuple(row[k]for k in ckey.split())
            v='' if row['event']=='complete' else 'flanked_'
            for key in ('skip','include'):assert int(row[key])==low[x][v+key]
            if x[-1] in ('Astrocytes','ExciteDG','ExciteCA','InhibNeuron'):
                assert (*x[:2],x[-1],row['event'])not in info
                info[*x[:2],x[-1],row['event']]=row
    dump(o/'cells259.tsv',' '.join(cell[0]),allcells)
    dump(o/'ends259.tsv',' '.join(end[0]),allends)
    def val(t,k):return float(t[k]) if t[k]!='NA'else math.nan
    for (a,m,g,e),t in sorted(info.items()):
        if g=='Astrocytes':continue
        s=info[a,m,'Astrocytes',e]
        delta=val(s,'equal_cell_mean')-val(t,'equal_cell_mean')
        checks.append([a,m,g,e,s['informative_cells'],t['informative_cells'],delta,val(s,'equal_omit_min')-val(t,'equal_omit_max'),val(s,'unit_omit_min')-val(t,'unit_omit_max')])
    dump(o/'contrasts259.tsv','age mouse lineage mode glial_cells other_cells equal_delta min_equal_remove_one_each min_pooled_remove_one_each',checks)
    rows=[]
    for (a,m,g,e),t in sorted(info.items()):
        if e!='complete':continue
        pool=defaultdict(Counter)
        for z in allends:
            if z[:2]!=[a,m] or z[4]!=g:continue
            u=dict(zip(list(end[0])[6:],map(int,z[6:])))
            for name in ('any',z[5]):pool[name].update(u)
            if z[5]in ('near_B_end','distal_other'):pool['beyond_C'].update(u)
        for name in ('any','near_C_end','near_B_end','beyond_C'):
            c=pool[name];n=sum(c[k]for k in ('skip','include','partial','neither','conflict'))
            yes=c['skip']+c['include'];ss=c['flanked_skip']+c['flanked_include']
            rows.append([a,m,g,name,n,yes,ratio(yes,n),c['skip'],ratio(c['skip'],yes),ss,ratio(c['flanked_skip'],ss),ratio(c['skip'],n),1-ratio(c['include'],n)])
    dump(o/'windows259.tsv','age mouse lineage window total complete coverage skip fraction strict strict_fraction lower upper',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))

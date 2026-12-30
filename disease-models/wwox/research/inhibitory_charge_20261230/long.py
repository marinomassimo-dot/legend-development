"""Sensitivity to coding-model length and local support, after inspecting first junction results."""
from isoforms import ids, contrast,read,emit
from pathlib import Path
from statistics import geometric_mean
from itertools import combinations
import sys
def main(d):
    anno=read(d/'link.tsv')
    raw=read(d/'counts.tsv')
    n=[int(e['reads'])/1e6 for e in read(d/'libraries.tsv')]
    event=[];results=[];sites=[]
    for gene,aa in [('SLC12A5',1000),('SLC12A2',1000),('NPTN',390),('GABRG2',450),('ATP2B3',1100)]:
        for t in anno:
            if t['site'].split(':')[0]!=gene:continue
            val=set(map(int,t['aa_options'].split(',')))
            flag=[max(val)>=aa, max(val)>=aa and min(val-{0})>=aa,min(val)>=aa,0<max(val)<aa]
            sites.append([gene,aa,t['site'],*map(int,flag)])
    emit(d/'mask.tsv','gene aa site compatible coding_only_long unambiguous_long short',sites)
    for recipe in ('total','q20','reverse'):
        vals={(r['key'],r['library']):int(r[recipe]) if recipe!='reverse' else int(r['total'])-int(r['forward']) for r in raw if ':' in r['key']}
        for k,mask in enumerate(['compatible','coding_only_long','unambiguous_long','short']):
            for length in ('all','spaced'):
                z={}
                for gene in sorted(set(x[0] for x in sites)):
                    keys=[s[2] for s in sites if s[0]==gene and s[3+k]]
                    if length=='spaced':
                        # Alternate links and abort spacing conflict. This reduces local overlap, not biological dependence.
                        keys=sorted(keys,key=lambda a:int(a.split(':')[2]))
                        keep=[]
                        for key in keys:
                            x,y=map(int,key.split(':')[2:4])
                            if all(x>int(z.split(':')[3])+86 for z in keep):keep.append(key)
                        keys=keep
                    a=[sum(vals[j,i]for j in keys)for i in ids]
                    event.append([gene,recipe,mask,length,len(keys),*a])
                    z[gene]=a
                    if not keys:continue
                    rpm=[v/u for v,u in zip(a,n)]
                    drop=[]
                    for j in keys:
                        r=contrast([(v-vals[j,i])/u for i,v,u in zip(ids,a,n)],True)
                        if r[2] is not None:drop.append(r[2])
                    results.append([gene,recipe,mask,length,'million',*contrast(rpm,True),len(drop),min(drop,default=None),max(drop,default=None)])
                a=z['SLC12A5'];b=z['SLC12A2']
                if min(a+b)>0:
                    for keep in [(0,1,2,3,4,5),(0,1,2,3),(0,1,4,5)]:
                        q=[a[i]/b[i] for i in keep]
                        r=contrast(q,True) if len(q)==6 else [geometric_mean(q[:2]),geometric_mean(q[2:]),geometric_mean(q[2:])/geometric_mean(q[:2]),None,None,None]
                        results.append(['KCC2/NKCC1',recipe,mask,length,''.join(str(i) for i in keep),*r,None,None,None])
    emit(d/'long_counts.tsv','gene subset mask coverage nsites '+' '.join(ids),event)
    emit(d/'long_results.tsv','gene subset mask coverage denominator ctrl ko ratio omit_min omit_max tail15 valid_sites removed_min removed_max',results)
if __name__=='__main__':main(Path(sys.argv[1]))

"""Contrasts of alternative ends. Counts per million refer to input reads."""
import itertools as it
import statistics as s
import csv
from choices import out,ic,rows
import math
d=out.parent/'drug_repurposing'/'vesicle_thiol'
accessions=[r['library'] for r in rows(ic/'libraries.tsv')]
exposure=[int(r['reads'])/1e6 for r in rows(ic/'libraries.tsv')]
def write(w,rule,side,type_,level,x):
    assert len(x)==6 and min(x)>=0
    # Differences on linear percentage scale or ratio of geometric means.
    def calc(y,k):
        f=s.mean if level=='pp' else s.geometric_mean
        a,b=f([x[i] for i in y]),f([x[i] for i in k])
        return (a,b,b-a if level=='pp' else b/a)
    ix=range(6)
    a,b,e=calc(ix[:2],ix[2:])
    null=[calc(c,[i for i in ix if i not in c])[2] for c in it.combinations(ix,2)]
    drop=[calc([0,1],p)[2] for p in it.combinations(ix[2:],2)]
    omit=[calc([i for i in ix[:2] if i!=k],[i for i in ix[2:] if i!=k])[2] for k in ix]
    extreme=sum(t>=e-1e-10 for t in null)if e>=(0 if level=='pp'else 1)else sum(t<=e+1e-10 for t in null)
    w.writerow([rule,side,type_,level,*[f'{z:.6f}'for z in [*x,a,b,e,min(omit),max(omit),min(drop),max(drop)]],extreme,f'{2*b-a:.6f}' if level=='pp'else 'NA'])
def main():
    raw={(r['feature'],r['run']):r for r in rows(d/'human_unit.tsv') if r['feature'].startswith('SNAP25')}
    with open('amount.tsv','w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow('rule side type unit C1 C2 K1 K2 K3 K4 center_C center_K change omit_min omit_max pair_min pair_max as_extreme_of15 missing_equal'.split())
        for r in rows('choices.tsv'):
            if not r['contrast'].startswith('SNAP'):continue
            side=r['contrast'].split('_')[-1]
            for label,metric in [('31_'+r['quality'],None)]+([('prior_'+v,v)for v in ('reads','five_words','Q20')]if r['quality']=='exact'else []):
                if metric:
                    a,b={'entry':('10284772:10293161','10284772:10292882'),'exit':('10293278:10296925','10292999:10296925')}[side]
                    u,v=[[int(raw['SNAP25:20:'+j,k][metric])for k in accessions] for j in (a,b)]
                else:
                    u,v=[[int(r[f+'_'+k]) for k in ('C1','C2','K1','K2','K3','K4')] for f in ('selected','alternative')]
                write(w,label,side,'distal_fraction','pp',[100*i/(i+j)for i,j in zip(u,v)])
                for name,vec in [('distal',u),('proximal',v),('both',[a+b for a,b in zip(u,v)])]:
                    write(w,label,side,name,'fold_cpm',[i/j for i,j in zip(vec,exposure)])
if __name__=='__main__':main()

"""Can changing the age mixture reproduce RPIA and predict PGD?"""
from pathlib import Path
import numpy as np
from itertools import combinations
import csv,argparse
from pv_transfer import save


def read(path):
    with path.open()as f:return list(csv.DictReader(f,delimiter='\t'))


def bounds(f,g,observed):
    # There are three equality constraints (two simplex sums and the RPIA contrast).
    # At every vertex at most three weights are positive. One arm is a single profile.
    # A ratio of positive linear forms lies between its extrema at vertices.
    if min(g)<=0 or min(f)<=0:return ['NA','NA']
    values=[]
    for arm,k in [('KO',observed),('WT',1/observed)]:
        for i,j in combinations(range(len(f)),2):
            if f[i]==f[j]:continue
            for other in range(len(f)):
                w=(k*f[other]-f[j])/(f[i]-f[j])
                if 0<=w<=1:
                    y=(w*g[i]+(1-w)*g[j])/g[other]
                    values.append(y if arm=='KO' else 1/y)
    if not values:return ['NA','NA']
    return [min(values),max(values)]


def main(work,out):
    inputs=read(work/'cofactor_human.tsv')
    obs={s['target']:s for s in inputs if s['reference']=='CPM'}
    ref=read(out/'pentose_age.tsv')
    samples=['early1','early2','late1','late2']
    table=[]
    for mode in ('none','exclude','strict'):
        for gate in ('GAD','VGLUT','either'):
            for method in ('two_library_means','individual_libraries'):
                def levels(g):
                    vals=np.array([[float(s[k]) for k in samples] for s in ref if s['mode']==mode and
                            s['gene']==g and gate in (s['gate'],'either')])
                    if method=='two_library_means':vals=vals.reshape(-1,2).mean(1)
                    return vals.ravel()
                for key in ['fold','omit_min','omit_max']:
                    value=float(obs['RPIA'][key])
                    for g in ['PGD','TKT','RPE','TALDO1']:
                        x,y=bounds(levels('RPIA'),levels(g),value)
                        r=obs[g]
                        table.append([mode,gate,method,key,value,g,x,y,r['fold'],r['omit_min'],r['omit_max']])
    save(out/'pentose_mix.tsv','mode gate method constraint RPIA target low high observed omit_min omit_max',table)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    p.add_argument('--inputs',type=Path,default=Path(__file__).parent)
    args=p.parse_args()
    main(args.inputs,args.out)

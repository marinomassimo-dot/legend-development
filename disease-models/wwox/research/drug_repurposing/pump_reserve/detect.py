"""Decompose RNA quantity and test the Ttr and combinatorial alternative."""
from nuclei import *
import csv
rows=[]
for policy in ('full','wide','clean','noTtr'):
    arms = f.st.prepare(F) if policy=='full' else arms
    z,weights=data(arms,policy)
    sets=[f.gate(*a,'astro',policy) for a in arms]
    def get(g):return np.concatenate([m[g][i] for (d,m,h),(i,x) in zip(arms,sets)])
    unpack='Atp1a2 Atp1b2 Ckb Fxyd1 Slc6a8'.split()
    a,b,c,x,u=[z[g] for g in unpack]
    sub=(b>0)&(c>0)
    for name in ['raw','s1.0.0','s1.0.1','s2.0.0','overlap','marker','undetected']:
        v=weights[name];w=v/v.sum(axis=1,keepdims=True)
        for mask,sel in [('all',np.ones(len(a),bool)),('B2+CKB',sub),('other',~sub),('Ttr',get('Ttr')>0),('noTtr',get('Ttr')==0),('TtrLow',get('Ttr')<=1),('TtrHigh',get('Ttr')>=10)]:
            if min(w@sel)==0:continue
            for g in unpack:
                m=z[g]
                scale=w@(sel*z['depth']);total=w@(sel*m)
                pos=w@(sel&(m>0))
                freq=pos/(w@sel)
                conditional=np.divide(total,pos,out=np.full(2,np.nan),where=pos!=0)
                allrates=total/scale
                rows.append([policy,name,mask,g,*((v>0)@sel.astype(int)),*((v>0)@(sel&(m>0)).astype(int)),*np.round([*freq,*conditional,divide(*allrates[::-1]),divide(*freq[::-1]),divide(*conditional[::-1])],5)])
with (P/'detect.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow('gate method subset gene nC nL hitsC hitsL fractionC fractionL intensityC intensityL depth_fold fraction_fold intensity_fold'.split())
 w.writerows(rows)

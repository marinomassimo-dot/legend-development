"""Diagnostic-only common mixture bound. Aggregate marker ratios are separate proxies."""
from pathlib import Path
from statistics import geometric_mean as gm,mean
from collections import defaultdict
import sys,math
from links import read,save
def main(d,o):
 ref={(r['gene'],r['type']):r for r in read(d/'normal.tsv') if r['area']=='Hippocampus' and r['age']=='P56'}
 lab={r['gsm']:r['label'] for r in read(d/'mapping.tsv')}
 mix=[];markers=[]
 for r in read(d/'adult.tsv'):
    g=r['gene']
    if r['order']!='sum' or r['quality']!='n' or r['metric']not in ('enter','leave') or g not in ['Nptn','Gabrg2','Snap25']:continue
    for kind in ('exon','share'):
        a,b=[float(ref[g,k][kind]) for k in ('ExciteNeuron','InhibNeuron')]
        u,v=float(r['WT'])/100,float(r['P47T'])/100
        delta=(v-u)/(b-a)
        feasible=int(all(min(a,b)<=p<=max(a,b) for p in (u,v)))
        t=abs(delta)
        mix.append([g,r['metric'],kind,a,b,u,v,feasible,delta,((1+t)/(1-t))**2 if t<1 else 'NA'])
 for q in ['n','high']:
    for order in ['1','2','sum']:
        x=defaultdict(lambda:defaultdict(int))
        for r in read(d/'shared.tsv'):
            if r['run_order']==order or order=='sum':x[r['gsm']][r['gene']]+=int(r[q])
        inh=['Gad1','Gad2','Slc32a1'];exc=['Camk2a','Slc17a7'];pv=['Pvalb','Syt2','Kcnc1']
        for left in [inh,pv]+[[g]for g in inh+pv]:
            for right in [exc]+[[g]for g in exc]:
                val={k:gm(x[k][i]for i in left)/gm(x[k][i]for i in right) for k in lab}
                def fold(omit):
                    return gm(v for k,v in val.items() if lab[k]=='P47T' and k!=omit)/gm(v for k,v in val.items()if lab[k]=='WT'and k!=omit)
                rng=[fold(k)for k in lab]
                markers.append([q,order,'+'.join(left),'+'.join(right),fold(None),min(rng),max(rng),fold('GSM6636878')])
 save(o/'mixture.tsv','gene junction ref exc inh ctrl P47T level_fit fraction_change min_odds_factor',mix)
 save(o/'marker_test.tsv','quality order numerator denominator fold low high no_flag',markers)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))

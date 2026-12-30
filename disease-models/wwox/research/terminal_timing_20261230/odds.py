"""Minimum composition multiplier with constant gene-specific multiplicative capture
bias in splice odds. See n11.md. Independent starting mixture allowed for each gene.
"""
import sys,math
from pathlib import Path
from links import read,save
from collections import defaultdict
def odds(p):
    return p/(1-p)
def main(d,o):
    refs=defaultdict(dict)
    for f in ('normal.tsv','normal_by_label.tsv'):
        for r in read(d/f):
            if r['area']!='Hippocampus' or r['type'] not in ('ExciteNeuron','InhibNeuron'):continue
            for key in ('exon','share'):
                if r.get(key,'NA')!='NA':
                    refs[r['gene'],r['age'],r.get('label','pool'),key][r['type']]=float(r[key])
    res=[]
    for r in read(d/'adult.tsv'):
        g=r['gene']
        if r['order']!='sum' or r['quality']!='n' or r['metric']not in ('enter','leave') or g not in ['Nptn','Gabrg2','Snap25']:continue
        u,v=float(r['WT'])/100,float(r['P47T'])/100
        s=math.sqrt(odds(v)/odds(u))
        for (h,age,lab,key),q in sorted(refs.items()):
            if g!=h:continue
            e,i=(q.get(k)for k in ('ExciteNeuron','InhibNeuron'))
            if not (e and i) or max(e,i)>=1:continue
            a=math.sqrt(odds(i)/odds(e))
            m=(math.sqrt(1.553)*a+1)/(math.sqrt(1.553)+a)
            if (a-1)*(s-1)<=0:note='opposite_or_flat';k='NA'
            elif abs(math.log(a))<=abs(math.log(s)):note='out_of_range';k='NA'
            else:
                t=(s*a-1)/(a-s);assert t>1
                k=t*t;note='possible'
                z=1/math.sqrt(k*(i/e)*((1-i)/(1-e)))
                y=lambda x:odds((e+x*i)/(1+x))
                assert math.isclose(y(z*k)/y(z),s*s)
            res.append([g,r['metric'],age,lab,key,e,i,s*s,a*a,m*m,note,k])
    save(o/'odds.tsv','gene metric age label source exc inh observed_OR class_OR extreme_OR_at_1.553 increasing_inhib min_K',res)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))

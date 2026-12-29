"""Post hoc stage transfer and held-out selection diagnostics in GSE158684."""
from pathlib import Path
import numpy as np
from collections import defaultdict
import csv, sys, gzip
P=Path(__file__).parent
sys.path.insert(0,str(P.parent/'gsh_entry'))
import entry as e
e.P=P
test="""Slc13a3 Slc13a5 Slc25a11 Slc25a10 Slc25a1 Mdh2 Pcx Mpc1 Mpc2 Gpt2 Gpt Acsf2 Etfa Etfb Etfdh Acadsb Slc7a6 Slc7a5 Slc7a10 Slc3a2 Srr Phgdh Psat1 Slc1a4 Slc1a5 Slc38a2
Slc38a3 Slc38a5 Slc38a1 Atp1a2 Mut Mcee Pcca Pccb Mmaa Mmab Glud1 Oxct1 Acadm Glul Slc1a2 Slc1a3 Gfap""".split()
markers='Aqp4 Aldh1l1 Sox9 Gja1 Aldoc S100b Itpr2 Gpc5'.split()
react='Vim Serpina3n C3 Lcn2'.split()
neg='Pdgfra Cspg4 Vcan Olig1 Mbp Plp1 Rbfox3 Dcx Snap25 Syt1 Kcnj8 Flt1 Pdgfrb Vtn Col1a1 Col1a2 Dcn Lum'.split()
def stages(root):
    with gzip.open(next((root/'geo/GSE158684').glob('*ctrl*features*')),'rt') as f:
        feat=[r.split('\t')[1] for r in f]
    with (P/'markers.tsv').open() as f:
        lst=list(csv.DictReader(f,delimiter='\t'))
    sig={}
    for k in ('early','late'):
        sig[k]=[r['gene'] for r in lst if r['stage']==k and feat.count(r['gene'])==1 and r['gene'] not in neg]
    return sig
def prepare(root):
    sig=stages(root)
    e.genes=sorted(set(test+neg+sig['early']+sig['late']))
    arms=[e.read(root,k,[]) for k in ('ctrl','ko')]
    e.genes=test.copy()
    for d,m,h in arms:
        def hits(panel):
            return sum((m[g]>0).astype(int) for g in panel)
        for k,gs in sig.items():
            for fold,ss in [('all',gs),('a',gs[::2]),('b',gs[1::2])]:
                h[k+fold]=hits(ss)
                m[k+fold]=h[k+fold].astype(float)
        for tag,z in [('line',markers),('stress',react),('contam',neg)]:h[tag]=hits(z)
        h['flags']=sum(h[tag] for tag in ('ex','inh','ol','vas','im'))
        h['p']=hits(['Aqp1','Foxj1','Kl'])
        m['glia']=h['line'].astype(float)
        m['leak']=h['contam'].astype(float)
        m['present5']=(m['Slc13a5']>0).astype(float)
    e.genes+=['earlyall','lateall','earlya','latea','earlyb','lateb','glia','leak','present5']
    return arms
def buckets(data,cell,mode):
    d,m,h=data
    mode,fold=mode.split('_')
    ok=(d>=500)&(h['line']>=3)&(h['p']<=1)&(h['flags']<=1)
    if mode=='clean':ok &= (h['flags']==0)
    if mode=='high':ok &= (h['line']>=4)
    if mode=='neg':ok &= (h['contam']==0)
    if mode=='ttr0':ok &= (m['Ttr']==0)
    if mode=='ttr1':ok &= (m['Ttr']>0)
    labels=[np.floor(2*np.log2(np.maximum(1,d)/500)),h['line']>=5,h['stress']>0]
    if mode=='plex':labels.append(m['Ttr']>0)
    if mode=='mixture':labels.append(np.minimum(h['contam'],2))
    if mode=='high':labels=labels[:1]+labels[2:]
    if fold!='none':
        labels.extend([np.minimum(h['early'+fold],2),np.minimum(h['late'+fold],3)])
    z=defaultdict(list)
    for i in np.flatnonzero(ok):
        z[tuple(int(v[i]) for v in labels)].append(i)
    return z
def main(root):
    a=prepare(root)
    e.strata=buckets
    rows=[]
    for mode in ['plain','clean','neg','high','mixture','plex','ttr0','ttr1']:
        for fold in (['none','all','a','b'] if mode=='plain' else ['none','all']):
            rows.extend(e.compare(a,'ast',mode+'_'+fold))
    e.save('stage','gate model gene bins mass nC nK uC uK hitC hitK totalC totalK ratio omitMin omitMax finite',rows)
if __name__=='__main__':main(Path(sys.argv[1]))

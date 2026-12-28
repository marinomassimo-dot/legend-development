"""Public WWOX biochemical alternatives. RNA capacity proxies only."""
import sys,csv,gzip,re,hashlib
from pathlib import Path
from collections import defaultdict
import numpy as np
P=Path(__file__).parent
sys.path.insert(0,str(P.parent/'gsh_entry'))
import entry as e
e.P=P
F=Path(sys.argv[1])
files=[]
def op(p):
    files.append([p.name,hashlib.sha256(p.read_bytes()).hexdigest()])
    return gzip.open(p,'rt')

targets="""Slc13a3 Nat8l Aspa Rimkla Rimklb Folh1 Slc13a2 Slc13a5
Slc25a10 Slc25a11 Glud1 Got1 Got2 Idh1 Idh2 Idh3a Pygl Pcx Glul Gls
Acss1 Acss2 Atp1a2 Atp1b2 Slc16a1 Slc16a7 Mpc1 Mpc2 Sdha Ogdh
Pcca Pccb Mmut Mut Mmaa Crat Cpt1a Acadm Gss Gclc Gsr Slc7a11
Slc1a2 Slc1a3 Aqp4 Aqp1 Cldn5 Slc22a8 Gfap Vim Lrrc8a Slc6a6""".split()
panels=dict(neuron='Syp Snap25 Map2 Rbfox3',oligo='Sox10 Olig2 Mog Myrf',
            mature='Mog Myrf Mag Plp1',astro='Aqp4 Aldh1l1 Sox9 Gja1 Aldoc S100b Itpr2 Gpc5',
            mesenchyme='Col1a1 Col1a2 Dcn Lum Crabp2 Aldh1a2',vascular='Pecam1 Cldn5 Flt1 Kdr')
use=set(targets+' '.join(panels.values()).split())
ann={}
base=F/'coordination/GC_220_ISOFORMS_20261217/source'
with op(base/'r92.gtf.gz') as f:
    for r in f:
        if '\ttranscript\t' not in r or 'gene_name "' not in r or r.split('gene_name "',1)[1].split('"',1)[0] not in use: continue
        a=dict(re.findall(r'(\w+) "([^"]+)"',r))
        t=a['transcript_id']+'.'+a['transcript_version']
        if a['transcript_biotype']=='protein_coding' and not any(k in r for k in ['cds_start_NF','cds_end_NF']):
            ann[t]=a['gene_name']
rows=[];raw=[]
def report(ctx,labs,z,c,k):
    C=[i for i,l in enumerate(labs) if l.startswith(c)]
    K=[i for i,l in enumerate(labs) if l.startswith(k)]
    I=C+K
    assert min(len(C),len(K))>=2
    v={g:z[g][I] for g in use if g in z}
    for name,p in panels.items():
        valid=[g for g in p.split() if g in v and min(v[g])>0]
        if len(valid)==len(p.split()):v[name]=np.exp(np.log([v[g] for g in valid]).mean(axis=0))
    def add(name,y):
        a,b=y[:len(C)],y[len(C):]
        if a.sum()==0:return
        omit=[np.delete(b,j).mean()/a.mean() for j in range(len(b))]
        omit.extend(b.mean()/np.delete(a,j).mean() for j in range(len(a)) if np.delete(a,j).sum()>0)
        rows.append([ctx,name,len(a),len(b),*[round(float(x),6) for x in (a.mean(),b.mean(),b.mean()/a.mean(),min(omit),max(omit))],len(omit)])
    for g,y in sorted(v.items()):
        raw.extend([[ctx,labs[i],g,round(float(x),8)] for i,x in zip(I,y)])
        add(g,y)
    for pair in ('Nat8l/Aspa Nat8l/neuron Aspa/oligo Aspa/mature Slc13a3/astro Slc13a3/mesenchyme Slc13a3/vascular Slc13a3/Nat8l Slc13a3/Aspa Slc13a3/Pcx Pcx/astro Atp1a2/astro Glul/astro Gss/astro Slc1a2/astro Slc16a1/astro').split():
        g,p=pair.split('/')
        if g in v and p in v and min(v[p])>0:
            v[pair]=v[g]/v[p]
            add(pair,v[pair])
    for name in ['oligo','mature']:
        l,r='Nat8l/neuron','Aspa/'+name
        if l in v and r in v and min(v[r])>0:add('balance_'+name,v[l]/v[r])
for region,acc in [('hip','GSE158681'),('ctx','GSE158682')]:
    with op(next((F/'geo'/acc).glob('*TPM_Table.txt.gz'))) as f:
        rd=csv.reader(f,delimiter='\t')
        labs=next(rd)[3:]
        z=defaultdict(lambda:np.zeros(len(labs)))
        for r in rd:
            t=r[0]
            if t not in ann:continue
            g=ann[t]
            a=np.array(r[3:],float)
            z[g]+=a
    if region=='hip':
        for name,c,k in [('Syn_H','S_Ctrl_','S_KO_'),('N_H','N_Ctrl_','N_KO_'),('global_H','WT_','KO_')]:report(name,labs,z,c,k)
    else:report('Syn_C',labs,z,'CRTX_S_Ctrl_','CRTX_S_KO_')
for human,path in [(False,F/'deepening_downloads/gse215425/GSE215425_processed_data.csv.gz'),(True,next((F/'geo/GSE156243').glob('*count_table.txt.gz')))]:
    with op(path) as f:
        rd=csv.reader(f,delimiter='\t')
        start=1 if human else 2
        labs=next(rd)[start:]
        z=defaultdict(lambda:np.zeros(len(labs)))
        total=np.zeros(len(labs))
        for r in rd:
            a=np.array(r[start:],float)
            total+=a
            g=r[start-1].capitalize()
            if g in use:z[g]+=a
        for g in z:z[g]*=1e6/total
    if human:report('W15',labs,z,'cwt','cko')
    else:
        for reg in ('HPC','PFC','CTX','CB'):report('P47T_'+reg,labs,z,reg+'_WT',reg+'_P47T')
e.save('ratios','model readout ref_n loss_n ref_mean loss_mean ratio omit_low omit_high finite',rows)
e.save('samples','model label gene expression',raw)
e.genes=[g for g in targets if g not in ('Mmut','Mut')]
e.tags.update(myelin="Mag Mog Plp1 Mbp",late="Myrf Opalin Cldn11",prog="Pdgfra Cspg4 Vcan",line="Olig1 Olig2 Sox10")
arms=[e.read(F,arm,files) for arm in ['ctrl','ko']]
e.save('matched','gate model gene bins mass nC nK uC uK hitC hitK totalC totalK ratio omitMin omitMax finite',
       [r for cell in ['ast','ex'] for mode in ('final','depth','noTtr') for r in e.compare(arms,cell,mode)])
e.save('inputs','file sha256',files)
# Sensitivity to oligodendroglial assignment, independent of Aspa.
def ol(data,cell,mode):
    d,m,h=data
    ok=(d>=500)&(h['ex']+h['inh']<=1)&(h['im']+h['vas']==0)&(h['pl']<2)
    if mode=='line':ok &= h['line']>=2
    else:ok &= (h['late']>=2)&(h['prog']==0)
    if mode=='myelin':ok &= h['myelin']>=3
    if mode=='state':
        ix=np.flatnonzero(ok)
        bins=defaultdict(list)
        for i in ix:bins[int(np.log2(d[i]/500)),int(h['myelin'][i]),int(h['late'][i])].append(i)
        return bins
    if mode=='both':ok &= h['line']>=2
    if mode=='broad':return {(0,):np.flatnonzero(ok)}
    return {i:np.flatnonzero(ok&(b==i)) for b in [(2*np.log2(np.maximum(d,1)/500)).astype(int)] for i in np.unique(b[ok])}
e.strata=ol
e.genes=['Aspa','Slc13a3','Mag','Mog','Plp1','Mbp','Opalin','Cldn11']
e.save('oligo','gate model gene bins mass nC nK uC uK hitC hitK totalC totalK ratio omitMin omitMax finite',
       [r for mode in ('line','broad','late','both','myelin','state') for r in e.compare(arms,'ol',mode)])
# Alternative denominator sets and toy steady-state stress test.
from itertools import combinations
sensitivity=[];scenarios=[]
for ctx in ['Syn_C','Syn_H','N_H','global_H']:
    vals=defaultdict(list)
    for model,label,g,x in raw:
        if model==ctx:vals[g].append(x)
    n=next(r[2] for r in rows if r[0]==ctx)
    def ratio(y):return np.mean(y[n:])/np.mean(y[:n])
    def geo(gs):return np.exp(np.mean(np.log([vals[g] for g in gs]),axis=0))
    for group in ['oligo','mature']:
        scores=[ratio(np.array(vals['Nat8l'])/geo(a)*geo(b)/vals['Aspa'])
            for a in combinations(panels['neuron'].split(),3) for b in combinations(panels[group].split(),3)]
        sensitivity.append([ctx,group,len(scores),sum(x>1 for x in scores),min(scores),max(scores)])
    # Relative NAA = relative input divided by effective relative clearance.
    r,a=ratio(vals['Nat8l']),ratio(vals['Aspa'])
    edge=(1-r)/(1-a) if a<1 else 'NA'
    for f in [0,.25,.5,.75,1]:
        scenarios.append([ctx,r,a,f,r/(1-f+f*a),edge])
e.save('sensitivity','model panel n above_one low high',sensitivity)
e.save('scenarios','model synthesis_proxy removal_proxy share pool_proxy threshold',scenarios)
# Hold the gate fixed and remove myelin transcripts from the library-size denominator.
out=[]
for mode in ['late','state']:
    bins=[ol(a,'ol',mode) for a in arms]
    keys=sorted(set(bins[0])&set(bins[1]))
    for drop in (False,True):
        sums=[]
        for b,(d,m,h) in zip(bins,arms):
            depth=d-sum(m[g] for g in e.tags['myelin'].split()) if drop else d
            sums.append(sum(min(len(t[k]) for t in bins)*np.array([m['Aspa'][b[k]].mean(),depth[b[k]].mean(),(m['Aspa'][b[k]]>0).mean()]) for k in keys))
        (cx,cd,cp),(kx,kd,kp)=sums
        out.append([mode,int(drop),cx/cd*1e6,kx/kd*1e6,(kx/kd)/(cx/cd),kp/cp])
e.save('dilution','gate omit_myelin ctrl_cpm ko_cpm ratio detection_ratio',out)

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

targets="""Slc38a1 Gpt2 Gls Slc38a3 Slc38a5 Pcx Hlcs Btd Slc5a6 Pcca Pccb Mccc1 Mccc2 Acaca Acacb Mpc1 Mpc2
Slc16a1 Slc16a7 Ldha Ldhb Pdha1 Pdk2 Pdk4 Acss1 Crat Me1 Me2 Me3 Pck2
Slc25a3 Slc25a4 Slc25a5 Atp5a1 Atp5b Ckb Ckmt1 Atp1a2 Atp1b2 Slc1a2
Slc1a3 Glul Gfap Hk1 Pgk1 Pkm Slc13a3 Gss Cs Idh3a Aco2 Vdac1 Tomm20
Ndufs1 Sdha Uqcrc2 Cox4i1""".split()
groups=dict(all_clients="Pcx Pcca Mccc1 Acaca Acacb",mito_clients="Pcx Pcca Mccc1",resp="Ndufs1 Sdha Uqcrc2 Cox4i1",synthase="Atp5a1 Atp5b",
            carrier="Mpc1 Mpc2",matrix="Cs Aco2 Idh3a",glycolysis="Hk1 Pgk1 Pkm",
            other_biotin="Pcca Mccc1 Acaca Acacb")
panels=dict(**groups,astro='Aqp4 Aldh1l1 Sox9 Gja1 Aldoc S100b Itpr2 Gpc5')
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
rows=[];raw=[];sizes={}
def report(ctx,labs,z,c,k):
    C=[i for i,l in enumerate(labs) if l.startswith(c)]
    K=[i for i,l in enumerate(labs) if l.startswith(k)]
    I=C+K
    sizes[ctx]=len(C)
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
    for g in targets+list(groups):
        for p in ['astro','resp','matrix','Pcx']:
            if p!=g and p in v and g in v and min(v[p])>0:add(g+'/'+p,v[g]/v[p])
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
            g={'Pc':'Pcx','Atp5f1a':'Atp5a1','Atp5f1b':'Atp5b'}.get(g,g)
            if g in use:z[g]+=a
        for g in z:z[g]*=1e6/total
    if human:report('W15',labs,z,'cwt','cko')
    else:
        for reg in ('HPC','PFC','CTX','CB'):report('P47T_'+reg,labs,z,reg+'_WT',reg+'_P47T')
e.save('ratios','model readout ref_n loss_n ref_mean loss_mean ratio omit_low omit_high finite',rows)
e.save('samples','model label gene expression',raw)
e.genes=targets.copy()
arms=[e.read(F,arm,files) for arm in ['ctrl','ko']]
e.save('inputs','file sha256',files)
# Separate RNA abundance from number of genes detected. Summed panels are not molecular activity.
for d,m,h in arms:
    for label,gs in groups.items():m[label]=sum(m[g] for g in gs.split())
e.genes+=list(groups)
original=e.strata
def strat(data,cell,mode):
    d,m,h=data
    bins=original(data,cell,mode if mode in ('final','depth','noTtr','balance','strict','subtract') else 'final')
    out=defaultdict(list)
    for k,I in bins.items():
        for i in I:
            if mode=='positive' and not m['Ttr'][i]:continue
            if mode=='strong' and h['ast'][i]+h['alt'][i]<5:continue
            if mode=='quiet' and h['react'][i]:continue
            if mode=='ttrDose':k2=k+(int(np.floor(np.log2(1+m['Ttr'][i]))),)
            else:k2=k
            out[k2].append(i)
    return out
e.strata=strat
modes=('final','depth','noTtr','balance','strict','subtract','positive','strong','quiet','ttrDose')
e.save('matched','gate model gene bins mass nC nK uC uK hitC hitK totalC totalK ratio omitMin omitMax finite',
       [r for cell in ['ast','ex'] for mode in (modes if cell=='ast' else ['final','balance']) for r in e.compare(arms,cell,mode)])
# Locate uptake/ligation signals. Groups explicitly overlap.
loc=[]
for arm,(d,m,h) in zip(['ctrl','ko'],arms):
    gates=dict(all=d>0,vascular=h['vas']>=2,plexus=h['pl']>=2,ex=h['ex']>=2,
               inh=h['inh']>=2,ol=h['ol']>=2,glia=(h['ast']+h['alt']>=3))
    for label,idx in gates.items():
        for g in ['Pcx','Slc5a6','Btd','Hlcs','Mpc1','Mpc2']:
            v=m[g][idx]
            loc.append([arm,label,g,len(v),int(d[idx].sum()),int(v.sum()),int((v>0).sum()),e.safe(1e6*v.sum(),d[idx].sum())])
e.save('location','arm gate gene n total umi positive cpm',loc)
# Challenge marker specificity using relaxed gates, retaining depth and astrocyte marker bands.
def relaxed(data,cell,mode):
    d,m,h=data
    count=h['ast']+h['alt']
    out=defaultdict(list)
    for i in np.flatnonzero((d>=500)&(count>=3)):
        flags=(h['ex'][i]+h['inh'][i],h['ol'][i],h['vas'][i]+h['im'][i],h['pl'][i])
        if mode=='one' and (max(flags)>1 or sum(flags[:3])>1):continue
        if mode=='two' and (max(flags)>1 or sum(flags[:3])>2):continue
        if mode=='core' and (h['ast'][i]<2 or max(flags)>1):continue
        if mode=='mixed' and max(flags)<2:continue
        if mode=='oneTtr':
            if max(flags)>1 or sum(flags[:3])>1:continue
            out[(int(2*np.log2(d[i]/500)),count[i]>=5,h['react'][i]>0,m['Ttr'][i]>0)].append(i)
            continue
        out[(int(2*np.log2(d[i]/500)),count[i]>=5,h['react'][i]>0)].append(i)
    return out
e.strata=relaxed
e.save('relaxed','gate model gene bins mass nC nK uC uK hitC hitK totalC totalK ratio omitMin omitMax finite',
       [r for mode in ('one','oneTtr','two','core','all','mixed') for r in e.compare(arms,'ast',mode)])
# Fixed expression test. Neither absolute concentrations nor enzyme activity are inferred.
rates={}
for table in ['matched','relaxed']:
    with (P/(table+'.tsv')).open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if r['gate']=='ast' and r['ratio']!='NA':
                rates.setdefault(r['model'],{})[r['gene']]=float(r['ratio'])
rows=[]
for mode,v in rates.items():
    for g in ['Mpc1','Mpc2','Hlcs','carrier','synthase','resp','matrix','other_biotin','Atp1a2','Vdac1','glycolysis']:
        if g in v:rows.append([mode,g,v[g],v['Pcx'],e.safe(v[g],v['Pcx'])])
e.save('relative','model module ratio pcx module_over_pcx',rows)
# Compare PC alone to alternative RNA pools of enzymes that require biotin.
# These do not measure actual demand.
results=[]
for mode,v in rates.items():
    if not v.get('Hlcs') or not v.get('Pcx'):continue
    for target in ['Pcx','mito_clients','all_clients','other_biotin']:
        results.append([mode,target,v['Hlcs'],v[target],e.safe(v['Hlcs'],v[target])])
e.save('clients','model client hlcs client_ratio relative',results)
# Count dependence on the definition of the proxy. The ratio has no kinetic units.
# A minimal conditional comparison at the same effective workload.
# Relative PC flux = total protein factor times joint use per molecule.
# These are algebraic requirements, not measured flux.
bound=[]
for name,v in [('constant',1.0)]+[(k,rates[k]['Pcx']) for k in ('final','balance','one','oneTtr','core','two')]:
    for elasticity in [0,.5,1]:
        protein=v**elasticity
        bound.append([name,v,elasticity,protein,1/protein])
e.save('bounds','model pcx_RNA assumed_elasticity assumed_protein break_even_use',bound)
# Decompose the count contrast. Detection and count among positives are conditional summaries.
def components(mode):
    bins=[(strat if mode in modes else relaxed)(a,'ast',mode) for a in arms]
    keys=sorted(set(bins[0])&set(bins[1]))
    for g in ['Pcx','Hlcs','Mpc1','Mpc2']:
        vs=[]
        for (d,m,h),b in zip(arms,bins):
            x=m[g]
            n,u,hits,dep=sum(min(len(w[k]) for w in bins)*np.array([1,x[b[k]].mean(),(x[b[k]]>0).mean(),d[b[k]].mean()]) for k in keys)
            vs.append((hits/n,u/hits if hits else 0,dep/n))
        (hc,uc,dc),(hk,uk,dk)=vs
        if hc:yield [mode,g,hc,hk,uc,uk,dc,dk,(hk/hc)*(uk/uc)*(dc/dk)]
e.save('components','model gene detected_C detected_K pos_C pos_K depth_C depth_K ratio',
       [r for mode in ('final','balance','one','oneTtr','core','two') for r in components(mode)])
# Recompute the astro gate WITHOUT the two transfer markers used in selection.
# Contrast is post hoc. Slc38a1 was added only after the external comparison.
for d,m,h in arms:
    h['alt']=h['alt']-(m['Slc1a3']>0)
    h['react']=h['react']-(m['Gfap']>0)
e.genes=['Mpc1','Mpc2','Pcx','Slc38a1','Slc1a3','Gfap','Atp1a2','Gpt2','Slc38a3','Slc38a5','Glul','Gls']
ind=[]
for mode in ['final','balance','one','oneTtr','core']:
    e.strata=strat if mode in modes else relaxed
    ind.extend(e.compare(arms,'ast',mode))
e.save('transfer','gate model gene bins mass nC nK uC uK hitC hitK totalC totalK ratio omitMin omitMax finite',ind)
# Adversarial check of the transferred pattern, conditional on GFAP detection or its absence.
# Neither Gfap nor Slc1a3 contributes to the astrocyte gate.
def stress(data,cell,mode):
    d,m,h=data
    bins=relaxed(data,cell,'one') if mode.endswith('Broad') else strat(data,cell,'final')
    out=defaultdict(list)
    for k,I in bins.items():
        for i in I:
            if mode.startswith('noGF') and m['Gfap'][i]:continue
            if mode.startswith('EAAT') and h['ast'][i]<1:continue
            out[k+(int(m['Gfap'][i]>0),)].append(i)
    return out
e.strata=stress
e.save('reactivity','gate model gene bins mass nC nK uC uK hitC hitK totalC totalK ratio omitMin omitMax finite',
       [r for mode in ('match','noGF','matchBroad','noGFBroad','EAAT','EAATBroad') for r in e.compare(arms,'ast',mode)])
# Post hoc glutamine handoff, avoiding any target in marker panels.
handoff=[]
for ctx in sorted(sizes):
    v=defaultdict(list)
    for model,label,g,x in raw:
        if model==ctx:v[g].append(x)
    n=sizes[ctx]
    if not n or not v['Slc38a3']:continue
    for name,panel in [('astro8',panels['astro']),('glial','Glul Slc1a2 Slc1a3'),('matrix',groups['matrix'])]:
        if not all(v[g] and min(v[g])>0 for g in panel.split()):continue
        def divide(l):
            y=np.array(v['Slc38a3'])/np.exp(np.mean(np.log([v[g] for g in l]),axis=0))
            return y[n:].mean()/y[:n].mean()
        pp=panel.split()
        oo=[divide([g for g in pp if g!=drop]) for drop in pp]
        handoff.append([ctx,n,len(v['Slc38a3'])-n,name,divide(pp),min(oo),max(oo)])
e.save('handoff','model n_ctrl n_loss panel ratio drop_min drop_max',handoff)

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

targets="""Slc38a1 Slc38a2 Slc38a3 Slc38a5 Slc1a4 Slc1a5 Gpt Gpt2 Gls Gls2 Glul Slc17a7 Slc32a1 Gad1 Gad2 Slc1a1 Slc1a2 Slc1a3 Atp1a2 Slc7a11
Slc6a11 Slc6a1 Slc6a13 Abat Aldh5a1 Adora1
Slc13a2 Slc13a3 Slc13a5 Slc25a1 Slc25a10 Slc25a11 Slc25a12 Slc25a13 Mdh1 Mdh2 Acly Me1 Me2 Me3 Fh1 Sdha Suclg1 Sucla2
Gldc Glud1 Got1 Got2 Ogdh Ogdhl Dld Dlst Pcx Hlcs Btd Slc5a6 Pcca Pccb Mcee Mut Mmaa Mmab Mmachc Mmadhc Tcn2 Cd320 Lmbrd1 Abcd4
Acss1 Acss2 Acss3 Acsm1 Acsm2 Acsm3 Acsm4 Acsm5 Acads Acadm Echs1 Hadh Acaa2 Acat1 Oxct1 Bdh1 Crat Slc16a1 Slc16a7 Slc16a3 Acsf2 Etfa Etfb Etfdh Acadsb Slc7a6 Slc7a5 Slc7a10 Slc3a2 Srr Phgdh Psat1
Mpc1 Mpc2 Gfap Ldha Ldhb Pdha1 Pdk2 Pdk4 Hk1 Pgk1 Pkm Cs Idh3a Aco2 Vdac1 Tomm20 Ndufs1 Uqcrc2 Cox4i1""".split()
groups=dict(resp="Ndufs1 Sdha Uqcrc2 Cox4i1",matrix="Cs Aco2 Idh3a",pcc="Pcca Pccb",
            odd="Pcca Pccb Mcee Mut",cobalamin="Mmaa Mmab",carrier="Mpc1 Mpc2",
            oxidation="Acadm Echs1 Hadh Acaa2",glutamine_out="Slc38a3 Slc38a5")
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
            g={'Mmut':'Mut','Fh':'Fh1','Pc':'Pcx','Atp5f1a':'Atp5a1','Atp5f1b':'Atp5b'}.get(g,g)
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
            if mode=='quiet' and h['react'][i]:continue
            out[k].append(i)
    return out
e.strata=strat
modes=('final','balance','strict','noTtr','quiet')
e.save('matched','gate model gene bins mass nC nK uC uK hitC hitK totalC totalK ratio omitMin omitMax finite',
       [r for cell in ['ast','ex','inh'] for mode in (modes if cell=='ast' else ['final','balance']) for r in e.compare(arms,cell,mode)])
# Locate uptake/ligation signals. Groups explicitly overlap.
loc=[]
for arm,(d,m,h) in zip(['ctrl','ko'],arms):
    gates=dict(all=d>0,vascular=h['vas']>=2,plexus=h['pl']>=2,ex=h['ex']>=2,
               inh=h['inh']>=2,ol=h['ol']>=2,glia=(h['ast']+h['alt']>=3))
    for label,idx in gates.items():
        for g in targets:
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
        if mode=='core' and (h['ast'][i]<2 or max(flags)>1):continue
        if mode=='oneTtr':
            if max(flags)>1 or sum(flags[:3])>1:continue
            out[(int(2*np.log2(d[i]/500)),count[i]>=5,h['react'][i]>0,m['Ttr'][i]>0)].append(i)
            continue
        out[(int(2*np.log2(d[i]/500)),count[i]>=5,h['react'][i]>0)].append(i)
    return out
e.strata=relaxed
e.save('relaxed','gate model gene bins mass nC nK uC uK hitC hitK totalC totalK ratio omitMin omitMax finite',
       [r for mode in ('one','oneTtr','core') for r in e.compare(arms,'ast',mode)])

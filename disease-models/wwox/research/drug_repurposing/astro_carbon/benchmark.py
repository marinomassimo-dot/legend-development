"""Cross-check a measured glutamine access phenotype in an independent perturbation.
Where provenance differs, compare centered within-study contrasts only.
"""
import csv,sys,gzip,re,hashlib
from pathlib import Path
from collections import defaultdict, Counter
from itertools import combinations
import numpy as np
import openpyxl
P=Path(__file__).parent
sys.path.insert(0,str(P.parent/'gsh_entry'))
import entry as e
e.P=P
F,E=map(Path,sys.argv[1:3])
files=[]
def source(p):
    files.append([p.name,hashlib.sha256(p.read_bytes()).hexdigest()])
    return p
def norm(g):return {'Mmut':'Mut'}.get(g,g)
def subset(X,ctx,labs,c,k):
    idx=[i for i,t in enumerate(labs) if t.startswith(c)]
    loss=[i for i,t in enumerate(labs) if t.startswith(k)]
    assert len(idx)>=2 and len(loss)>=2
    data[ctx]=({g:v[idx+loss] for g,v in X.items()},len(idx))
data={}
with gzip.open(source(E/'GSE302277_series_matrix.txt.gz'),'rt') as f:
    rows=[r[1:] for r in csv.reader(f,delimiter='\t') if r and (r[0]=='!Sample_title' or (r[0]=='!Sample_characteristics_ch1' and r[1].startswith('Sex: ')))]
    meta={re.sub(r'_S\d+$','',x):y.split()[-1] for x,y in zip(*rows)}
with gzip.open(source(E/'GSE302277_normalized_countsSNAT3.csv.gz'),'rt') as f:
    rd=csv.reader(f)
    labs=next(rd)[4:]
    assert sorted(labs)==sorted(meta)
    ref=[i for i,s in enumerate(labs) if s.endswith('_wt')]
    loss=[i for i,s in enumerate(labs) if s.endswith('_cKO')]
    assert (len(ref),len(loss))==(5,4)
    sexes=[meta[labs[i]] for i in ref+loss]
    A={r[0]:(norm(r[2]),np.array(r[4:],float)[ref+loss]) for r in rd if r[3]=='protein_coding'}
    freq=Counter(g for g,v in A.values())
    A={id:(g,v) for id,(g,v) in A.items() if freq[g]==1 and g}
data['endo']=({g:v for g,v in A.values()},5)
book=openpyxl.load_workbook(source(E/'GSE302277_Final_results_240226_SNAT3.xlsx'),read_only=True,data_only=True)
rd=book.worksheets[0].values
assert next(rd)[5].startswith('log2FoldChange KO')
calls={};allhits=0
for r in rd:
    if isinstance(r[8],(int,float)) and r[8]<.05:
        allhits+=1
        if r[0] in A:
            g=A[r[0]][0]
            assert norm(r[2])==g
            calls[g]=r[5]
annotation={}
with gzip.open(source(F/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz'),'rt') as f:
    for r in f:
        if '\ttranscript\t' not in r or 'cds_start_NF' in r or 'cds_end_NF' in r:continue
        a=dict(re.findall(r'(\w+) "([^"]+)"',r))
        if a['transcript_biotype']!='protein_coding' or 'gene_name' not in a:continue
        annotation[a['transcript_id']+'.'+a['transcript_version']]=norm(a['gene_name'])
for acc,arms in [('GSE158681',[('Syn_H','S_Ctrl_','S_KO_'),('Nestin_H','N_Ctrl_','N_KO_'),('global_H','WT_','KO_')]),
                 ('GSE158682',[('Syn_C','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
    with gzip.open(source(next((F/'geo'/acc).glob('*TPM_Table.txt.gz'))),'rt') as f:
        rd=csv.reader(f,delimiter='\t');labs=next(rd)[3:]
        z=defaultdict(lambda:np.zeros(len(labs)))
        for r in rd:
            if r[0] in annotation:z[annotation[r[0]]]+=np.array(r[3:],float)
    for args in arms:subset(z,args[0],labs,*args[1:])
wb=openpyxl.load_workbook(source(E/'GSE237321_counts_all_samples.xlsx'),read_only=True,data_only=True)
rd=wb.worksheets[0].values;labs=next(rd)[1:]
z=defaultdict(lambda:np.zeros(len(labs)))
for r in rd:z[norm(r[0])]+=np.array(r[1:],float)
subset(z,'KA_input',labs,'PBS_input_','KA_input_')
subset(z,'KA_IP',labs,'PBS_IP_','KA_IP_')
XTRA=set('Slc38a3 Wwox'.split())
markers={r['gene'] for r in csv.DictReader(open(P/'markers.tsv'),delimiter='\t')}
genes=sorted(set.intersection(*[set(data[x][0]) for x in ('endo','Syn_H','KA_input')]))
def allpos(z,g):
    return min(z[g])>0 and np.isfinite(z[g]).all()
genes=[g for g in genes if all(allpos(data[x][0],g) for x in ('endo','Syn_H','KA_input'))]
print('all q<.05, unique coding, common positive, common calls',allhits,len(calls),len(genes),len(set(genes)&set(calls)))
D=np.log2([data['endo'][0][g] for g in genes])
def bysex(i,x):
    return (np.mean(x[:,[j for j in i if sexes[j]=='male']],axis=1)+np.mean(x[:,[j for j in i if sexes[j]=='female']],axis=1))/2
delta=bysex(range(5,9),D)-bysex(range(5),D)
delta-=np.median(delta)
robust={g for g,d in zip(genes,delta) if g in calls and calls[g]*d>0}
# Each gene gets a background specific to the reference and the recipient context,
# among genes outside the precomputed q < .05 set. No match on the sign of the recipient change.
out=[];target=[]
audit=set('Slc38a3 Slc38a5 Slc38a1 Slc38a2 Cldn5 Mfsd2a Abcb1a Slco1a4 Pecam1 Esam Pdgfrb Atp1a2 Slc1a2 Slc1a3 Aqp4 Aldh1l1 Slc13a5 Slc13a3 Mmaa Mut Gpt2 Gls Glul Gfap Phgdh Kcnj10 Mpc1 Mpc2'.split())
for ctx,(z,n) in data.items():
    use=[g for g in genes if g in z and allpos(z,g)]
    v=np.log2([z[g] for g in use])
    # Relative log expression. Center each sample on the median difference from gene mean.
    v-=np.median(v-v.mean(axis=1,keepdims=True),axis=0)
    k=v.shape[1]-n
    diff=v[:,n:].mean(axis=1)-v[:,:n].mean(axis=1)
    for i,g in enumerate(use):
        if g in audit:target.append([ctx,g,n,k,round(diff[i],5),round(calls[g],5) if g in calls else 'NA'])
    if ctx=='endo':continue
    abund=np.stack([np.log2([data['endo'][0][g] for g in use]).mean(axis=1),v.mean(axis=1)],axis=1)
    abund=(abund-abund.mean(axis=0))/abund.std(axis=0)
    peers=np.array([i for i,g in enumerate(use) if g not in calls and g not in XTRA])
    for scheme in ['coding','sex_direction','high_signal']:
        A={i:calls[g] for i,g in enumerate(use) if g in calls and g not in XTRA and
                 (scheme=='coding' or g in robust) and
                 (scheme!='high_signal' or (abs(calls[g])>=.25 and g not in markers and min(z[g])>=1))}
        if not A:continue
        sel=np.array(list(A))
        direction=np.sign(list(A.values()))
        match=np.stack([peers[np.argsort(((abund[peers]-abund[i])**2).sum(axis=1))[:50]] for i in sel])
        adj=v[sel]-v[match].mean(axis=1)
        # One block for each sign, giving the same weight to up and down.
        for sign in (-1,1,0):
            if sign:
                ix=(direction==sign)
                if sum(ix)==0:continue
                weights=ix*sign/sum(ix)
            else:
                if set(direction)!={-1.,1.}:continue
                weights=np.array([s/(2*sum(direction==s)) for s in direction])
                ix=np.ones(len(direction),bool)
            score=weights@adj
            obs=score[n:].mean()-score[:n].mean()
            omit=[score[n:].mean()-np.delete(score[:n],i).mean() for i in range(n)]
            omit.extend(np.delete(score[n:],i).mean()-score[:n].mean() for i in range(k))
            perms=[]
            for ids in combinations(range(n+k),n):
                m=np.isin(np.arange(n+k),ids)
                perms.append(score[~m].mean()-score[m].mean())
            # Descriptive reference only. Repeated genes and sample structure preclude a gene test.
            d=adj[:,n:].mean(axis=1)-adj[:,:n].mean(axis=1)
            out.append([ctx,scheme,sign,n,k,len(use),int(sum(ix)),int(sum(direction[ix]>0)),
                        *[round(a,6) for a in (np.mean((d*direction)[ix]>0),weights@diff[sel],obs,min(omit),max(omit))],
                        int(sum(np.array(perms)>=obs-1e-10)),len(perms)])
e.save('benchmark','contrast selection direction refs loss eligible genes up aligned_fraction raw_d adjusted_d omit_low omit_high at_least allocations',out)
e.save('selected','contrast gene refs loss relative_log2 endo_published_log2_q05_only',target)
# Independent whole-hippocampus development. The P1 duplicate columns do not enter either contrast.
rd=openpyxl.load_workbook(source(E/'GSE79380_complete_GEO_rnaseq.xlsx'),read_only=True,data_only=True).worksheets[0].values
labs=next(rd)[10:22]
assert [sum(t.startswith(p) for t in labs) for p in ['P7_','P15_','P30_']]==[3,3,6]
counts=Counter()
z={}
for r in rd:
    if not r[0] or not isinstance(r[0],str):continue
    g=norm(r[0]);counts[g]+=1
    z[g]=np.array(r[10:22],float)
z={g:v for g,v in z.items() if counts[g]==1}
subset(z,'P7_vs_P15',labs,'P15_','P7_')
subset(z,'P15_vs_P30',labs,'P30_','P15_')
contexts=['Syn_H','Syn_C','Nestin_H','global_H','KA_input','P7_vs_P15','P15_vs_P30']
universe=[g for g in genes if all(g in data[c][0] and allpos(data[c][0],g) for c in contexts)]
def logdata(c):
    z,n=data[c]
    v=np.log2([z[g] for g in universe])
    v-=np.median(v-v.mean(axis=1,keepdims=True),axis=0)
    return v
L={c:logdata(c) for c in contexts+['endo']}
def effects(c):
    n=data[c][1]
    return L[c][:,n:].mean(axis=1)-L[c][:,:n].mean(axis=1)
age1,age2,injury=map(effects,contexts[-2:]+['KA_input'])
out=[]
check=[]
pool=np.array([i for i,g in enumerate(universe) if g not in calls and g not in XTRA])
for scheme in ['coding','high_signal']:
    # Fixed across every recipient, no cohort-specific cutoff on the response amplitudes.
    indices=[i for i,g in enumerate(universe) if g in robust and g not in XTRA and
             (scheme=='coding' or (abs(calls[g])>=.25 and g not in markers and min(data['Syn_H'][0][g])>=1))]
    signs=np.array([np.sign(calls[universe[i]]) for i in indices])
    weights=np.array([s/(2*sum(signs==s)) for s in signs])
    for c in contexts:
        v=L[c];n=data[c][1];k=v.shape[1]-n
        for tag,extra in [('abundance',[]),('plus_age',[age1,age2]),('plus_age_injury',[age1,age2,injury])]:
            if extra and c.startswith('P'):continue
            if len(extra)==3 and c=='KA_input':continue
            cov=np.stack([L['endo'].mean(axis=1),v.mean(axis=1),*extra],axis=1)
            cov=(cov-cov.mean(axis=0))/cov.std(axis=0)
            nearest=np.stack([pool[np.argsort(((cov[pool]-cov[i])**2).sum(axis=1))[:50]] for i in indices])
            for size in (10,50):
                near=nearest[:,:size]
                adj=v[indices]-v[near].mean(axis=1)
                est=weights@adj
                d=est[n:].mean()-est[:n].mean()
                def compare(q):
                    return float(weights@(q[indices]-q[near].mean(axis=1)))
                om=[est[n:].mean()-np.delete(est[:n],i).mean() for i in range(n)]
                om.extend(np.delete(est[n:],j).mean()-est[:n].mean() for j in range(k))
                aligned=np.mean((adj[:,n:].mean(axis=1)-adj[:,:n].mean(axis=1))*signs>0)
                out.append([c,scheme,tag,size,len(universe),len(signs),int(sum(signs>0)),
                    *np.round([d,min(om),max(om),aligned,compare(age1),compare(age2),compare(injury)],6)])
                if size==50 and scheme=='coding' and tag=='plus_age_injury' and c in ('Syn_H','Nestin_H'):
                    for i,h in zip(indices,near):
                        g=universe[i];q=effects(c)
                        check.append([c,g,*np.round([calls[g],q[i],q[i]-q[h].mean(),age1[i],age2[i],injury[i]],5)])
e.save('age_challenge','recipient scheme match k universe panel up score omit_min omit_max aligned age1_residual age2_residual KA_residual',out)
e.save('age_contributions','recipient gene endo recipient_d matched_residual P7_P15 P15_P30 KA_input',check)
e.save('benchmark_inputs','file sha256',files)

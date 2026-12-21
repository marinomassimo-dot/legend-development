# ADV-783. python3 -I ko_vector_expectation.py <files_dir> <f013_ranked.json> <top132_grp.json> <outdir>
# Same class rule as ADV-780 (copied from ADV-774 nuc_class.py). Variants of the composition expectation for the Syn1 column.
#  A  control vectors, KO fractions            (= ADV-780)
#  B  KO vectors for all classes, KO fractions (= KO pseudobulk vs control pseudobulk; composition AND within-class change)
#  C  KO vector for MOL only, control vectors elsewhere
#  D  KO vectors for the five OL-lineage classes only
#  E  as B after removing the KO MOL nuclei with zero UMI of Plp1+Mbp+Mobp (selects on the tested genes: a circular, one-way bound)
# Bootstrap: nuclei resampled within arm (one pool per genotype: lower bound on uncertainty, not an animal-level interval).
import sys,gzip,json,collections,numpy as np,statistics as st
fd,rj,tj,out=sys.argv[1:5]
R=json.load(open(rj)); T=json.load(open(tj))
for a,b in zip(R[:132],T): assert a['symbol']==b['symbol']; a['grp']=b['grp']
by={r['symbol']:r for r in R}
cn=["exc","inh","astro","microglia","OPC","COP","NFOL","MFOL","MOL"]
markers=["Slc17a7 Camk2a Satb2","Gad1 Gad2 Slc32a1","Aqp4 Aldh1l1 Slc1a2","Cx3cr1 P2ry12 Csf1r","Pdgfra Cspg4 Cspg5 Pcdh15","Gpr17 Neu4 Bmp4 Vcan","Tcf7l2 Itpr2 Enpp6 Bcas1 Tmem2 Fyn Casr","Mal Mog Opalin Serinc5 Mag","Klk6 Apod Pmp22 Slc5a11 Ermn Hapln2"]
ms=[g.split() for g in markers]; allm={g for m in ms for g in m}
ol=[r['symbol'] for r in R[:132] if r['grp']=='OL' and r['log2FoldChange']<0]
rep=['Coq4','Coq2','Coq7','Coq9','Gamt','Ckmt1','Ckb','Slc6a8','Gatm','Gpd2','Rfk','Flad1','Slc52a2','Slc52a3','Gfap','Gpt2','Smox','Slc6a6','Txnip']
neg=['Slc17a7','Camk2a','Satb2','Gad1','Gad2','Slc32a1','Aqp4','Aldh1l1','Slc1a2']
top=[r['symbol'] for r in R[:132]]
genes=list(dict.fromkeys(ol+rep+neg+top+['Plp1','Mbp','Mobp']))
arms={}
for arm in ['ctrl','ko']:
    p=fd+'/geo/GSE158684/GSE158684_%s_filtered_'%arm
    names=[r.split('\t')[1] for r in gzip.open(p+'features.tsv.gz','rt')]
    with gzip.open(p+'matrix.mtx.gz','rt') as f:
        dims=next(r for r in f if not r.startswith('%')); n=int(dims.split()[1])
        M=np.fromstring(f.read(),dtype=np.int64,sep=' ').reshape(-1,3)
    lib=np.bincount(M[:,1]-1,weights=M[:,2],minlength=n); keep=lib>=500
    idx=collections.defaultdict(list)
    for i,g in enumerate(names,1): idx[g].append(i)
    le={}
    for g in allm:
        sel=M[np.isin(M[:,0],idx[g])]; le[g]=np.log2(1+np.bincount(sel[:,1]-1,weights=sel[:,2],minlength=n)[keep]*1e6/lib[keep])
    cl=np.column_stack([np.mean([le[g] for g in m if g in le],axis=0) for m in ms])
    arms[arm]=dict(M=M,names=names,lib=lib,keep=keep,cl=cl,n=n,idx=idx)
scale=np.percentile(np.concatenate([a['cl'] for a in arms.values()]),99,axis=0)
Z={}
for arm,a in arms.items():
    norm=a['cl']/scale; cls=np.where(norm.max(1)>=.2,norm.argmax(1),-1)
    full=-np.ones(a['n'],int); full[np.where(a['keep'])[0]]=cls
    nuc=np.where(full>=0)[0]                       # assigned nuclei (barcode index)
    pos=-np.ones(a['n'],int); pos[nuc]=np.arange(len(nuc))
    X=np.zeros((len(nuc),len(genes)))
    for j,g in enumerate(genes):
        ii=a['idx'].get(g)
        if not ii: continue
        sel=a['M'][np.isin(a['M'][:,0],ii)]; k=pos[sel[:,1]-1]; m=k>=0
        np.add.at(X[:,j],k[m],sel[m,2])
    Z[arm]=dict(X=X,cls=full[nuc],lib=a['lib'][nuc])
    print(arm,'assigned',len(nuc),dict(zip(cn,np.bincount(full[nuc],minlength=9))))
assert list(np.bincount(Z['ctrl']['cls'],minlength=9))==[1596,246,417,167,242,63,121,186,119] and list(np.bincount(Z['ko']['cls'],minlength=9))==[1262,293,479,171,352,78,95,49,94]
gi={g:j for j,g in enumerate(genes)}
tri=[gi['Plp1'],gi['Mbp'],gi['Mobp']]
def tabs(z,keepmask=None):
    c=z['cls'] if keepmask is None else z['cls'][keepmask]; X=z['X'] if keepmask is None else z['X'][keepmask]; L=z['lib'] if keepmask is None else z['lib'][keepmask]
    N=np.bincount(c,minlength=9).astype(float); S=np.stack([np.bincount(c,weights=X[:,j],minlength=9) for j in range(X.shape[1])]); Lc=np.bincount(c,weights=L,minlength=9)
    return N,S,Lc
def expect(ct,kt,variant,tc):
    # ct,kt = (N,S,L) for control and KO; returns log2 expected KO/ctrl for every gene
    Nc,Sc,Lc=ct; Nk,Sk,Lk=kt; fc=Nc/Nc.sum(); fk=Nk/Nk.sum()
    use={'A':[],'B':list(range(9)),'C':[8],'D':[4,5,6,7,8],'E':list(range(9))}[variant]
    Ev=Sc/np.maximum(Nc,1); Lv=Lc/np.maximum(Nc,1)
    for c in use: Ev[:,c]=Sk[:,c]/max(Nk[c],1); Lv[c]=Lk[c]/max(Nk[c],1)
    # KO mixture uses KO fractions; the reference is always the control pool (control vectors, control fractions)
    num=(Ev@fk)/(Lv@fk); ref=(Sc/np.maximum(Nc,1)@fc)/((Lc/np.maximum(Nc,1))@fc)
    with np.errstate(divide='ignore',invalid='ignore'): return np.log2(num/ref)
V='ABCDE'
def build(zc,zk,drop=False):
    ct=tabs(zc); kt=tabs(zk)
    out={v:expect(ct,kt,v,None) for v in 'ABCD'}
    if drop:
        z=zk['X'][:,tri].sum(1); mk=~((zk['cls']==8)&(z==0)); out['E']=expect(ct,tabs(zk,mk),'E',None)
    return out
est=build(Z['ctrl'],Z['ko'],drop=True)
obs=np.array([by[g]['syn'] if g in by else np.nan for g in genes])
ols=[gi[g] for g in ol]
def summ(e):
    x=e[ols]; r=obs[ols]-x; ok=np.isfinite(r)
    return dict(exp_med=float(np.median(x[ok])),res_med=float(np.median(r[ok])),res_q1=float(np.percentile(r[ok],25)),res_q3=float(np.percentile(r[ok],75)),
                corr=float(np.corrcoef(obs[ols][ok],x[ok])[0,1]),n_obs_lt_exp=int(np.sum(obs[ols][ok]<x[ok])),n=int(ok.sum()),n_nan=int((~ok).sum()))
S={v:summ(est[v]) for v in V}
# bootstrap nuclei within arm
rng=np.random.default_rng(20261221); B=500; bs={v:[] for v in V}
for b in range(B):
    zs={}
    for arm in ('ctrl','ko'):
        z=Z[arm]; i=rng.integers(0,len(z['cls']),len(z['cls'])); zs[arm]=dict(X=z['X'][i],cls=z['cls'][i],lib=z['lib'][i])
    try: e=build(zs['ctrl'],zs['ko'],drop=True)
    except Exception: continue
    for v in V:
        r=(obs[ols]-e[v][ols]); r=r[np.isfinite(r)]
        if len(r)>=40: bs[v].append(np.median(r))
for v in V: S[v]['res_med_boot95']=[float(np.percentile(bs[v],2.5)),float(np.percentile(bs[v],97.5))]; S[v]['boot_n']=len(bs[v])
# decomposition of the 45-gene median: A = composition with control vectors; B-A = within-class change at KO fractions
d=est['B'][ols]-est['A'][ols]
S['within_class_part_median_B_minus_A']=float(np.nanmedian(d))
# pool-level agreement of the nuclei pseudobulk (B) with bulk, over all 132, and for non-OL genes
t=[gi[g] for g in top if g!='Wwox']; ok=np.isfinite(est['B'][t])
nonol=[gi[g] for g in top if g!='Wwox' and by[g]['grp']!='OL']
S['B_vs_obs_all132_corr']=float(np.corrcoef(obs[t][ok],est['B'][t][ok])[0,1])
okn=np.isfinite(est['B'][nonol]); S['B_vs_obs_nonOL_corr']=float(np.corrcoef(obs[nonol][okn],est['B'][nonol][okn])[0,1]); S['B_vs_obs_nonOL_n']=int(okn.sum())
S['A_vs_obs_nonOL_corr']=float(np.corrcoef(obs[nonol][okn],est['A'][nonol][okn])[0,1])
S['classifier_marker_genes_among_45']=[g for g in ol if g in allm]
# per-gene table
with open(out+'/variants_per_gene.tsv','w') as f:
    f.write('set\tsymbol\tsyn1_obs\texpA_ctrl_vectors\texpB_KO_vectors_all\texpC_KO_MOL_only\texpD_KO_OL_lineage\texpE_B_minus_zero3gene_MOL\tresA\tresB\tresC\tresD\tresE\n')
    def row(s,g):
        j=gi[g]; e=[est[v][j] for v in V]; o=obs[j]
        f.write('%s\t%s\t%.2f\t'%(s,g,o)+'\t'.join('%.2f'%x for x in e)+'\t'+'\t'.join('%.2f'%(o-x) for x in e)+'\n')
    for g in ol: row('OL45',g)
    for g in rep: row('report',g)
    for g in neg: row('neg',g)
json.dump(S,open(out+'/summary.json','w'),indent=1)
print(json.dumps(S,indent=1))

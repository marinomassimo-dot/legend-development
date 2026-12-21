# ADV-780. Run: python3 -I composition_model.py <ranked.json> <ctrl_U.npy> <ko_U.npy> <names.npy> <outdir>
# Inputs are the ADV-774 temp extracts (ranked File013 json; per-class UMI matrices re-derived from GSE158684 with the
# same recorded rule: 9 marker-composite classes, library >= 500 UMI, class = argmax of composite/99th percentile if >= 0.2).
import sys,json,collections,itertools,numpy as np,statistics as st
rj,cu,ku,nm,out=sys.argv[1:6]
R=json.load(open(rj)); T=json.load(open(rj.replace('f013_ranked','top132_grp')))  # T = first 132 rows with lineage label (ADV-774 grp013.py)
for a,b in zip(R[:132],T): assert a['symbol']==b['symbol']; a['grp']=b['grp']; a['ratio']=b['ratio']; a['umi']=b['umi']
names=np.load(nm); Uc=np.load(cu); Uk=np.load(ku)
cn=["exc","inh","astro","microglia","OPC","COP","NFOL","MFOL","MOL"]
Nc=np.array([1596,246,417,167,242,63,121,186,119],float)   # printed by nuc_class.py, ctrl, assigned nuclei
Nk=np.array([1262,293,479,171,352,78,95,49,94],float)      # KO
fc=Nc/Nc.sum(); fk=Nk/Nk.sum()
idx=collections.defaultdict(list)
for i,g in enumerate(names): idx[g].append(i)
Dc=Uc.sum(0)   # total UMI per class (all genes) for CPM
E=Uc/Nc        # per-nucleus mean UMI, gene x class (control)
tot_per_nuc=E.sum(0)  # all-gene UMI per nucleus in each class
def mix(f): return E.T@f if False else None
# normalisation: bulk is size-factor normalised, so compare composition-share of total (CPM of the mixture)
def exp_ratio(g,fko):
    ii=idx.get(g)
    if not ii: return None
    e=E[ii].sum(0)
    if Uc[ii].sum()<30: return None
    tc=(E.sum(0)@fc); tk=(E.sum(0)@fko)
    return np.log2(((e@fko)/tk)/((e@fc)/tc))
def fko_with(mf,mo):
    f=fk.copy(); f[7]=mf; f[8]=mo
    rest=[j for j in range(9) if j not in (7,8)]
    f[rest]=fk[rest]/fk[rest].sum()*(1-mf-mo); return f
mf0,mo0=fk[7],fk[8]
grid=[(a*mf0,b*mo0) for a in (0.5,0.75,1,1.5,2,2.5,3) for b in (0.5,1,1.5)]   # MFOL KO fraction 0.5x..3x observed; MOL 0.5x..1.5x
print('ctrl fractions',dict(zip(cn,np.round(fc,4)))); print('KO fractions ',dict(zip(cn,np.round(fk,4))))
print('MFOL ctrl %.4f KO obs %.4f (sweep %.4f-%.4f);  MOL ctrl %.4f KO obs %.4f (sweep %.4f-%.4f)'%(fc[7],mf0,.5*mf0,3*mf0,fc[8],mo0,.5*mo0,1.5*mo0))
by={r['symbol']:r for r in R}
def one(g):
    r=by.get(g)
    if r is None: return None
    base=exp_ratio(g,fk)
    if base is None: return dict(sym=g,obs=r['syn'],exp=None,res=None,rng=None,robust='uninformative',nul=r['nul'],nes=r['nes'])
    sw=[exp_ratio(g,fko_with(a,b)) for a,b in grid]
    res=[r['syn']-s for s in sw]
    robust='yes_neg' if max(res)<0 else 'yes_pos' if min(res)>0 else 'sign_flips'
    return dict(sym=g,obs=r['syn'],exp=base,res=r['syn']-base,rng=(min(sw),max(sw)),rmin=min(res),rmax=max(res),robust=robust,nul=r['nul'],nes=r['nes'])
# ---- Step 0 table
top=R[:132]
with open(out+'/step0_top132_lineage_control_vectors.tsv','w') as f:
    f.write('rank\tsymbol\tensg\tlog2FC_pooled\tpadj\tnull_l2\tnestin_l2\tsyn1_l2\tlineage\tspecificity_ratio\tctrl_nuclei_UMI\t'+'\t'.join('ctrlCPM_'+c for c in cn)+'\t'+'\t'.join('ctrlUMIperNucleus_'+c for c in cn)+'\n')
    for i,r in enumerate(top,1):
        ii=idx.get(r['symbol'])
        if ii: cpm=Uc[ii].sum(0)*1e6/Dc; pn=E[ii].sum(0)
        else: cpm=pn=np.full(9,np.nan)
        f.write('\t'.join(str(x) for x in [i,r['symbol'],r['ensg'],r['log2FoldChange'],r['padj'],'%.3f'%r['nul'],'%.3f'%r['nes'],'%.3f'%r['syn'],r['grp'],r['ratio'],r['umi']])+'\t'+'\t'.join('%.2f'%x for x in cpm)+'\t'+'\t'.join('%.4f'%x for x in pn)+'\n')
with open(out+'/step0_class_fractions.tsv','w') as f:
    f.write('class\tctrl_nuclei\tko_nuclei\tctrl_fraction\tko_fraction\tctrl_total_UMI\n')
    for k,c in enumerate(cn): f.write('%s\t%d\t%d\t%.5f\t%.5f\t%d\n'%(c,Nc[k],Nk[k],fc[k],fk[k],Dc[k]))
# ---- calibration
ol=[r['symbol'] for r in top if r['grp']=='OL' and r['log2FoldChange']<0]
posres=[one(g) for g in ol]; posres=[x for x in posres if x and x['exp'] is not None]
neg_sets={'exc':'Slc17a7 Camk2a Satb2','inh':'Gad1 Gad2 Slc32a1','astro':'Aqp4 Aldh1l1 Slc1a2'}
negres={k:[one(g) for g in v.split()] for k,v in neg_sets.items()}
bias=[x['res'] for x in posres]
print('POSITIVE n=%d (OL, down, in top132): obs median %.2f, expected median %.2f, residual median %.2f (IQR %.2f..%.2f), obs/exp same sign %d/%d, |exp|<|obs| %d/%d'%(
 len(posres),st.median(x['obs'] for x in posres),st.median(x['exp'] for x in posres),st.median(bias),np.percentile(bias,25),np.percentile(bias,75),
 sum(1 for x in posres if x['exp']<0),len(posres),sum(1 for x in posres if abs(x['exp'])<abs(x['obs'])),len(posres)))
print('corr(obs,exp) on positives: %.2f'%np.corrcoef([x['obs'] for x in posres],[x['exp'] for x in posres])[0,1])
for k,v in negres.items():
    print('NEG',k,[(x['sym'],round(x['obs'],2),None if x['exp'] is None else round(x['exp'],2)) for x in v if x])
# ---- genes to report + all 132
rep=['Coq4','Coq2','Coq7','Coq9','Gamt','Ckmt1','Ckb','Slc6a8','Gatm','Gpd2','Rfk','Flad1','Slc52a2','Slc52a3','Gpnmb','Gfap','Gpt2','Smox','Slc6a6','Pex6','Txnip']
with open(out+'/model_residuals.tsv','w') as f:
    f.write('set\tsymbol\tsyn1_obs_l2\tnull_l2\tnestin_l2\texp_l2_at_observed_fractions\texp_range_over_sweep\tresidual_at_observed\tresidual_range_over_sweep\tsign_robust\tctrl_UMI_nuclei\ttop_ctrl_class\n')
    def row(s,g):
        x=one(g)
        if x is None: f.write('%s\t%s\tNOT_IN_SHEET\n'%(s,g)); return
        ii=idx.get(g); u=Uc[ii].sum(0) if ii else np.zeros(9)
        tc=cn[int(np.argmax((E[ii].sum(0)) if ii else np.zeros(9)))] if ii and u.sum()>0 else ''
        if x['exp'] is None: f.write('%s\t%s\t%.2f\t%.2f\t%.2f\tNA\tNA\tNA\tNA\tuninformative(<30 UMI)\t%d\t%s\n'%(s,g,x['obs'],x['nul'],x['nes'],int(u.sum()),tc)); return
        f.write('%s\t%s\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f..%.2f\t%.2f\t%.2f..%.2f\t%s\t%d\t%s\n'%(s,g,x['obs'],x['nul'],x['nes'],x['exp'],x['rng'][0],x['rng'][1],x['res'],x['rmin'],x['rmax'],x['robust'],int(u.sum()),tc))
    for g in rep: row('report',g)
    for g in ol: row('calib_pos',g)
    for k,v in neg_sets.items():
        for g in v.split(): row('calib_neg_'+k,g)
    for r in top:
        if r['symbol'] not in ol and r['symbol'] not in rep: row('top132_other',r['symbol'])
print('\nREPORT GENES')
for g in rep:
    x=one(g)
    if x is None: print(g,'not in sheet'); continue
    if x['exp'] is None: print('%-8s obs %.2f  uninformative'%(g,x['obs'])); continue
    print('%-8s obs %+.2f  exp %+.2f [%+.2f..%+.2f]  res %+.2f [%+.2f..%+.2f] %s'%(g,x['obs'],x['exp'],x['rng'][0],x['rng'][1],x['res'],x['rmin'],x['rmax'],x['robust']))
# ---- extra diagnostics (added after first run): where the reported genes sit in the calibration residual distribution,
# and whether any fraction in the sweep (or beyond it, down to MFOL=0 / MOL=0) could close the calibration gap
rs=np.array(sorted(bias))
print('\nCALIBRATION residual range over the 45: min %.2f max %.2f (more negative = observed fall larger than expected)'%(rs.min(),rs.max()))
for g in ('Coq4','Gamt','Flad1','Gpd2','Ckmt1'):
    x=one(g); print('%-6s residual %+.2f sits at %d%% of the 45 calibration residuals (share of the 45 with residual <= this)'%(g,x['res'],round(100*np.mean(rs<=x['res']))))
for lab,(a,b) in {'sweep edge MFOL 0.5x MOL 0.5x':(.5*mf0,.5*mo0),'MFOL 0 MOL 0 (beyond sweep, limit case)':(0.0,0.0),'ctrl-equal fractions (null)':(fc[7],fc[8])}.items():
    ex=[exp_ratio(g,fko_with(a,b)) for g in ol]; ex=[e for e in ex if e is not None]
    print('%-42s median expected on the 45: %+.2f  (observed median %+.2f)'%(lab,st.median(ex),st.median(x['obs'] for x in posres)))

"""Mixture feasibility only. Fixed class expression is a stress test, not a deconvolution."""
from iso import *
marks={'vesicle':'Syp Sv2a Vamp2 Syn1','release':'Syt1 Stx1a Snap25 Stxbp1','pan':'Rbfox3 Map2 Tubb3 Elavl3','projection':'Slc17a7 Camk2a Satb2','GABA':'Gad1 Gad2 Slc32a1','astro':'Aldh1l1 Slc1a2 Slc1a3 Aqp4','micro':'C1qa Tmem119 P2ry12 Cx3cr1','early_ol':'Pdgfra Cspg4 Vcan','late_ol':'Mbp Plp1 Mog Mag','ol':'Sox10 Olig1 Olig2','vascular':'Cldn5 Flt1 Pecam1','reactive':'Gfap Vim','house':'Actb Gapdh Rplp0 Hprt Tbp Polr2a','metabolism':'Ckb Hk1 Pgk1 Mpc1','cycle':'Cltc Ap2m1','V1':'Atp6v1a Atp6v1b2 Atp6v1c1 Atp6v1d Atp6v1e1 Atp6v1f Atp6v1g1 Atp6v1h','V0other':'Atp6v0b Atp6v0c Atp6v0d1'}
classes={'Astrocyte':'astro','Microglia':'micro','Endothelial':'vascular','OPC':'early_ol','NFO':'ol','MO':'late_ol'}
neur=['vesicle','release','pan','projection','GABA']
def read(p):return list(csv.DictReader(open(p),delimiter='\t'))
def extract(root):
    gtf=root/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz'
    ok={}; genes=set(' '.join(marks.values()).split())
    with gzip.open(gtf,'rt') as f:
        for l in f:
            if '\ttranscript\t' not in l or 'gene_name "' not in l or 'transcript_biotype "protein_coding"' not in l:continue
            g=l.split('gene_name "',1)[1].split('"')[0]
            if g not in genes or 'cds_start_NF' in l or 'cds_end_NF' in l:continue
            a=dict(re.findall(r'(\w+) "([^"]+)"',l.split('\t')[-1]))
            ok[a['transcript_id']+'.'+a['transcript_version']]=g
    print('Absent',sorted(genes-set(ok.values())))
    src=[];rows=[]
    for acc in ['GSE158681','GSE158682']:
        path=next((root/'geo'/acc).glob('*TPM_Table.txt.gz'))
        src.append([acc,path.name,digest(path)])
        with gzip.open(path,'rt') as f:
            it=csv.reader(f,delimiter='\t');names=next(it)[3:];v=defaultdict(lambda:np.zeros(len(names)))
            for r in it:
                if r[0] in ok:v[ok[r[0]]]+=np.array(r[3:],float)
        for g in sorted(v):
            rows.extend([n,g,y] for n,y in zip(names,v[g]))
    save('mixture_markers.tsv','sample gene TPM',rows)
    save('mixture_inputs.tsv','series file sha256',src)
def compute():
    pure=read('pure.tsv');raw=read('a1_tpm.tsv');tpm=read('mixture_markers.tsv')
    pop=defaultdict(list)
    for r in pure:pop[r['context']].append(float(r['C_frac']))
    tab=[];prediction=[];scale=[];per=[];stress=[]
    for group in ['Syn_H','Syn_C','Nestin_H','global_H']:
        local=[r for r in raw if r['group']==group];names=[r['sample'] for r in local if r['category']=='total']
        idx=([i for i,n in enumerate(names) if 'Ctrl' in n or n.startswith('WT')],[i for i,n in enumerate(names) if 'KO' in n])
        assert len(names)==sum(map(len,idx))
        dat=defaultdict(lambda:np.zeros(len(names)))
        for r in local:dat[r['category']][names.index(r['sample'])]=float(r['value'])
        for r in tpm:
            if r['sample'] in names:dat[r['gene']][names.index(r['sample'])]=float(r['TPM'])
        for key,panel in marks.items():
            assert not any(g not in dat for g in panel.split()),key
            dat[key]=sum(dat[g] for g in panel.split())
            per.append([group,key,*omit(dat[key],idx)])
            for outcome in ['Cplus','skip','total']:
                scale.append([group,outcome,key,*omit(dat[outcome]/dat[key],idx)])
                ratios=[]
                for g in panel.split():
                    alt=dat[key]-dat[g]
                    if min(alt)>0:ratios.append(omit(dat[outcome]/alt,idx)[2])
                stress.append([group,outcome,key,len(ratios),min(ratios),max(ratios)])
        c,k=omit(dat['Cplus_frac'],idx)[:2]
        for kind,ganchor in classes.items():
            for n in [*pop['Neuron'],np.mean(pop['Neuron'])]:
                for a in [*pop[kind],np.mean(pop[kind])]:
                    x,y=(c-a)/(n-a),(k-a)/(n-a)
                    valid=0<x<1 and 0<y<1
                    need=y*(1-x)/x/(1-y) if valid else np.nan
                    main=n==np.mean(pop['Neuron']) and a==np.mean(pop[kind])
                    tab.append([group,kind,'mean' if main else 'sensitivity',n,a,x,y,need])
                    if not main:continue
                    for nanchor in neur:
                        r=dat[nanchor]/dat[ganchor]
                        rc,rk=omit(r,idx)[:2];fc=rk/rc
                        # Ratio of group-mean marker sums is a second, non-identical proxy.
                        mc,mk=omit(dat[nanchor],idx)[:2];gc,gk=omit(dat[ganchor],idx)[:2]
                        fm=mk/mc*gc/gk
                        p=lambda u:a+(n-a)*(x*u)/(1-x+x*u) if valid else np.nan
                        prediction.append([group,kind,nanchor,ganchor,need,fc,fm,c,k,p(fc),p(fm),k-p(fm)])
    head='control_mean KO_mean geo_ratio loo_min loo_max diff_loo_min diff_loo_max'
    save('mixture_anchors.tsv','arm anchor '+head,per)
    save('mixture_scale.tsv','arm category anchor '+head,scale)
    save('mixture_drop.tsv','arm category anchor n_omitted low high',stress)
    save('mixture_need.tsv','arm glia source n_share other_share wC wKO required_odds_ratio',tab)
    save('mixture_predictions.tsv','arm other ref1 ref2 required_odds_ratio avg_ratio_fold ratio_avg_fold obs_C obs_KO pred_avg_ratio pred_ratio_avg resid_ratio_avg',prediction)
if __name__=='__main__':
    if len(sys.argv)>1:extract(Path(sys.argv[1]))
    compute()

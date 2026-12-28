"""Public tissue follow-up. Arithmetic ratios, leave-one and lineage sensitivity."""
from membrane import e,P,np,sys,Path
import gzip,csv,re,hashlib
from collections import defaultdict
F=Path(sys.argv[1])
files=[]
def op(p):
    files.append([p.name,hashlib.sha256(p.read_bytes()).hexdigest()])
    return gzip.open(p,'rt')

refs='Aqp4 Aldh1l1 Sox9 Gja1 Aldoc S100b Itpr2 Gpc5'.split()
targets=['Slc13a3','Slc22a8','Slc15a2','Slc7a11','Gss','Gclc','Atp1a2']
panels={
 'arachnoid':'Ptgds Nphs2 Serpind1 Sult1a1 Nupr1',
 'barrier':'Lypd2 Dapl1 Asgr1 Itgbl1 Itih2 Klf5 Cdh1',
 'mesenchyme':'Col1a1 Col1a2 Dcn Lum Crabp2 Aldh1a2',
 'vascular':'Pecam1 Cldn5 Flt1 Kdr',
 'plexus':'Ttr Aqp1 Kl',
 'early_glia':'Slc1a3 Glul Sox9 Aldh1l1',
 'mature_glia':'Aqp4 Slc1a2 Gja1 Aldoc',
 'neuronal':'Syp Snap25 Map2 Rbfox3',
 'generic':'Ppia Rplp0 Hprt Gusb Tbp',
 'oligo':'Sox10 Olig2 Mog Myrf',
 'astro8':' '.join(refs)}
use=set(refs+targets+' '.join(panels.values()).split())
ann={}
length=defaultdict(int)
cds=defaultdict(list)
base=F/'coordination/GC_220_ISOFORMS_20261217/source'
with op(base/'r92.gtf.gz') as f:
    for r in f:
        if 'gene_name "' not in r or r.split('gene_name "',1)[1].split('"',1)[0] not in use:continue
        row=r.split('\t')
        if row[2] not in ('transcript','exon','CDS'):continue
        a=dict(re.findall(r'(\w+) "([^"]+)"',r))
        t=a['transcript_id']+'.'+a['transcript_version']
        if row[2]=='exon':length[t]+=int(row[4])-int(row[3])+1
        if row[2]=='CDS':cds[t].append((int(row[3]),int(row[4])))
        if row[2]=='transcript':
            full=a['transcript_biotype']=='protein_coding' and not any(k in r for k in ['cds_start_NF','cds_end_NF'])
            ann[t]=a['gene_name'],a['transcript_name'],a['transcript_biotype'],int(full)
e.save('isoforms','id gene name class complete_CDS length_nt CDS_nt coding_coordinates',[[t,*a,length[t],sum(y-x+1 for x,y in cds[t]),','.join(f'{x}-{y}' for x,y in cds[t]) or '-'] for t,a in ann.items() if a[0]=='Slc13a3'])
rows=[];raw=[];check=[];mix=[]
def report(ctx,labs,z,c,k):
    C=[i for i,l in enumerate(labs) if l.startswith(c)]
    K=[i for i,l in enumerate(labs) if l.startswith(k)]
    assert min(len(C),len(K))>=2
    R=np.array([z[g] for g in refs]).T
    assert np.min(R[C+K])>0
    ref=np.exp(np.log(R[C+K]).mean(axis=1))
    for name,panel in panels.items():
        valid=[g for g in panel.split() if g in z and min(z[g][C+K])>0]
        if len(valid)<2:
            check.append([ctx,name,','.join(valid) or '-',len(valid),'NA','NA','NA','NA'])
            continue
        def adjustment(genes):
            r=np.ones(len(labs))
            r[C+K]=np.exp(np.log([z[g][C+K] for g in genes]).mean(axis=0))
            y=z.get('Slc13a3_coding',z['Slc13a3'])/np.where(r>0,r,1)
            return e.safe(r[K].mean(),r[C].mean()),e.safe(y[K].mean(),y[C].mean())
        a,b=adjustment(valid)
        drop=[adjustment([x for x in valid if x!=g])[1] for g in valid]
        check.append([ctx,name,','.join(valid),len(valid),a,b,min(drop),max(drop)])
    if 'Slc13a3_coding' in z:
        for w in [0,.25,.5,.75,1]:
            v=z['Slc13a3-201']+w*z['Slc13a3-202']
            y=v[C+K]/ref
            mix.append([ctx,w,e.safe(v[K].mean(),v[C].mean()),e.safe(y[len(C):].mean(),y[:len(C)].mean())])
    for g,v in z.items():
        raw.extend([[ctx,labs[i],g,round(v[i],6)] for i in C+K])
        if g not in targets and not g.startswith("Slc13a3"):continue
        v=v[C+K]
        for adj,y in [('none',v),('glia',v/ref)]:
            def effect(j):
                c=[val for i,val in enumerate(y) if i<len(C) and i!=j]
                k=[val for i,val in enumerate(y) if i>=len(C) and i!=j]
                return e.safe(np.mean(k),np.mean(c))
            oo=[effect(i) for i in range(len(y))]
            oo=[i for i in oo if i!='NA']
            rows.append([ctx,g,adj,len(C),len(K),round(np.mean(y[:len(C)]),6),round(np.mean(y[len(C):]),6),effect(-1),min(oo,default='NA'),max(oo,default='NA'),len(oo)])
for region,acc in [('hip','GSE158681'),('ctx','GSE158682')]:
    with op(next((F/'geo'/acc).glob('*TPM_Table.txt.gz'))) as f:
        rd=csv.reader(f,delimiter='\t')
        labs=next(rd)[3:]
        z=defaultdict(lambda:np.zeros(len(labs)))
        seen=set()
        for r in rd:
            t=r[0]
            if t not in ann:continue
            g,name,typ,full=ann[t]
            a=np.array(r[3:],float)
            z[g]+=a
            if g=='Slc13a3':
                assert int(r[1])==length[t]
                seen.add(t)
                z[name]+=a
                if full:z['Slc13a3_coding']+=a
    assert seen=={t for t,v in ann.items() if v[0]=='Slc13a3'}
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
e.save('adjustments','model panel markers n panel_ratio adjusted_ratio drop_gene_min drop_gene_max',check)
e.save('weights','model shorter_weight ratio glial_ratio',mix)
e.save('bulk','model gene ref n_ctrl n_loss mean_ctrl mean_loss ratio omit_low omit_high finite',rows)
e.save('samples','model label gene expression',raw)
e.save('bulk_inputs','file sha256',files)

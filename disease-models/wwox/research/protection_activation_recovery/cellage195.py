"""Aggregate mouse PSI at matched feature coordinates, within class vs between classes.
python3 cellage195.py IG1_CACHE 193_SCRATCH 195_CACHE OUTPUT.
"""
from general194 import *
def save(f,name,cols,rr):
    def val(v):
        if not isinstance(v,(float,np.floating)):return v
        return round(float(v),7) if math.isfinite(v) else 'NA'
    write_table(f/(name+'195.tsv'),cols,[[val(x)for x in r]for r in rr])
regs=['VisCortex','Hippocampus']
cts=['ExciteNeuron','InhibNeuron','Astro','Oligo']
points=['P14','P21','P28','P56']
def annotated(cache):
    # Ensembl stable gene IDs rather than gene symbol alone
    wanted={r['in_ids'].split(',')[0] for r in rows}
    ann={}
    with gzip.open(cache/'gtf.gz','rt')as f:
        for l in f:
            if '\ttranscript\t' not in l:continue
            t=l.split('transcript_id "')[1].split('"')[0]
            if t not in wanted:continue
            ann[t]=l.split('gene_id "')[1].split('"')[0]
    loc=defaultdict(list)
    for r in read('mapping193.tsv'):
        if r['series']=='age' and r['edge']in ('L','R'):loc[r['event']].append(r)
    panel=[]
    for r in rows:
        L,R=sorted(loc[r['event']],key=lambda w:int(w['start']))
        exon='_'.join([L['chr'],str(int(L['end'])+1),str(int(R['start'])-1),L['strand']])
        panel.append((exon,ann[r['in_ids'].split(',')[0]]))
    return panel
def get(path,kind,panel):
    with gzip.open(path/('altExonUsage_devel_'+kind+'.gz'),'rt')as f:
        rd=csv.reader(f,delimiter='\t')
        cells=next(rd)[2:]
        values={}
        for r in rd:
            k=(r[0],r[1].split('.')[0])
            assert k not in values
            values[k]=np.array([np.nan if v=='NA' else float(v) for v in r[2:]])
    z=np.stack([values.get(k,np.full(len(cells),np.nan))for k in panel])
    present=np.array([k in values for k in panel])
    labels={k:z[:,j] for j,k in enumerate(cells)}
    return labels,present
def run(cache,scratch,path,out):
    check(cache,'ig1.sha256')
    check(path,'long195.sha256')
    cols=annotated(cache)
    data,have=get(path,'type',cols)
    layers,sub=get(path,'subtype',cols)
    focus=['Nptn','Gabrg2','Grin1','Atp2b3','Slc25a25','Kcnma1','Kidins220']
    records=[]
    for j in np.flatnonzero(np.isin(genes,focus)):
        for reg,age in product(regs,points):
            records.append([genes[j],ids[j],*cols[j],int(have[j]),int(sub[j]),reg,age,
                            *(data[age+'_'+reg+'_'+ct][j] for ct in cts)])
    save(out,'cellage','gene event exon geneID present in_subtypes region age '+' '.join(cts),records)
    summary=[];tested=[];masks=[];comparisons=[]
    target,good,reads=reference(scratch,'P7','P15')
    for model,scope,labels,m,y,t in source(cache):
        if scope!='coding' or model not in ('S_CTX','S_HIP'):continue
        region=regs[model=='S_HIP']
        n=len(labels)
        v=y@diffmat(n,m).T
        base=off&(t>=5)
        primary=base&good&(reads>=20)&(np.abs(target)>=.1)
        for early,late in [('P14','P21'),('P14','P28'),('P14','P56'),('P21','P28')]:
            def getcol(age,ct):return data[age+'_'+region+'_'+ct]
            A,B=[np.stack([getcol(age,k) for k in cts])for age in (early,late)]
            ex,inh,ac,ol=A-B
            both=np.isfinite([ex,inh]).all(0)
            within=np.minimum(abs(ex),abs(inh))
            distance=np.abs((A[0:1]-A[1:2])).ravel()
            cross=np.maximum(distance,abs(B[0]-B[1]))
            consistent=(np.sign(ex)==np.sign(inh))&both
            for label,s in [('coding',base),('early',primary)]:
                subtag=[model,early,late,label]
                summary.append([*subtag,sum(s),sum(have&s),sum(sub&s),sum(s&np.isfinite(ex)),sum(s&np.isfinite(inh)),
                                sum(s&both),sum(s&consistent),sum(s&consistent&(within>=.05)),sum(s&consistent&(within>=.05)&(cross<=.10)),
                                sum(s&np.isfinite(A[:4]).all(0)&np.isfinite(B[:4]).all(0))])
                for lim in [.05,.1,.2]:
                    for ct,d in zip(cts+['both','class_stable'],[ex,inh,ac,ol,ex,ex]):
                        sel=s&(abs(d)>=lim)
                        if ct in ('both','class_stable'):
                            sel&=consistent&(within>=lim)
                            if ct=='class_stable':sel&=(cross<=.10)
                        if not sel.any():continue
                        rec,r=record([*subtag,ct,lim],v*np.sign(d[:,None]),sel,n)
                        tested.append(rec)
                        if label=='early':
                            comparisons.append([*subtag,ct,lim,sum(sel),sum(sel&(target*d>0))])
                if early=='P14' and late=='P21' and label=='early':
                    for i in np.flatnonzero(s):
                        masks.append([model,genes[i],ids[i],*cols[i],int(have[i]),target[i],v[i,0],*A[:,i],*B[:,i]])
    print('matched',sum(have),sum(sub),'over',len(rows))
    pre='model early late set'
    save(out,'support',pre+' events listed subtype diff_exc diff_inh both same agree05 near10 all4',summary)
    save(out,'within',pre+' type min_shift events genes aligned median omit_min omit_max ge total',tested)
    save(out,'timing',pre+' type min_shift events same_early',comparisons)
    save(out,'linked','model gene event exon geneID present P7vsP15 Wwox '+' '.join(age+k for age in ['P14','P21']for k in cts),masks)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))

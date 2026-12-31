"""Public mouse matched within-tag forebrain contrasts and healthy cell-type sensitivity. Run as peer388.py."""
from peer388 import *
from profiles177 import reference, CELL
def analyze_regions(out):
    names,data=counts(); names=np.array(names)
    regions=['HPC','PFC','CTX']
    keep=[np.array([s.startswith(r+'_')for s in names])for r in regions]
    assert all([s.split('_',1)[1]for s in names[m]]==[s.split('_',1)[1]for s in names[keep[0]]] for m in keep)
    mut,male,w,obs=labels(names[keep[0]])
    rows=[]
    for gene in ['C3AR1','C3','VGF','TREM2','GABBR1','GABBR2','HCAR2','ITGAM','P2RY12','AIF1','SLC32A1']:
        for tag in ['raw','myeloid','resident','phagocyte']:
            den=[]if tag=='raw'else [i for i in panels[tag].split()if i!=gene]
            if any(k not in data or (data[k][np.logical_or.reduce(keep)]<=0).any() for k in [gene]+den):continue
            log=np.stack([np.log(data[gene][m])-np.mean([np.log(data[g][m])for g in den]or[0.],axis=0)for m in keep])
            for group,x in [*zip(regions,log),('HPC_vs_PFC',log[0]-log[1]),('HPC_vs_CTX',log[0]-log[2]),('HPC_vs_both',log[0]-log[1:].mean(0))]:
                est=w@x
                rows.append([gene,tag,group,*[np.exp(x[mut&mask].mean()-x[~mut&mask].mean())for mask in [male,~male]],np.exp(est[obs]),int((est>=est[obs]-1e-10).sum()),int((abs(est)>=abs(est[obs])-1e-10).sum()),len(est)])
    dump(out/'region388.tsv','gene denominator region male female both ge abs_ge assignments',rows)
def sensitivity(out):
    paths,genes=prepare();idx={k:i for i,k in enumerate(genes)}
    res=[]
    for study,c,data in design(paths,set(genes)):
        x=np.zeros((len(idx),len(c)))
        for g,kind,l,y in data.values():
            if kind=='protein_coding':x[idx[g]]+=y
        res.append(series(x,c,None))
    names,z=counts()
    keep=np.array([s.startswith('HPC_')for s in names]);m,sex,w,o=labels(np.array(names)[keep])
    x=np.stack([z[k][keep]if k in z else np.zeros(sum(keep))for k in genes])
    res.append(series(x,~m,sex))
    ref=idx['C3AR1']
    keys,raw=reference();lookup=dict(zip(keys,raw.mean(axis=2)))
    g=np.stack([lookup.get(k,np.zeros(len(CELL)))for k in genes])
    pc=g/g.sum(axis=1,keepdims=True).clip(min=1e-9)
    distance=np.linalg.norm(np.sqrt(pc)-np.sqrt(pc[ref]),axis=1);mi=CELL.index('Microglia')
    rows=[];nearest=[]
    for tag,scope in [('hip',[0,1,2]),('hip_p47t',[0,1,2,4]),('cortex',[3]),('p47t',[4])]:
        p,ctrl,full,low=np.stack([res[k]for k in scope]).transpose(2,1,0)
        valid=p.astype(bool).all(1)&(pc.argmax(1)==mi)&(np.arange(len(genes))!=ref)
        assert pc[ref].argmax()==mi
        nearest_order=np.where(valid)[0][np.argsort(distance[valid],kind='stable')]
        for g_i in [ref,*nearest_order[:20]]:
            nearest.append([tag,genes[g_i],distance[g_i],pc[g_i,mi],g[g_i,mi],np.exp(full[g_i].min())])
        for group,mask in [('all',valid),('top20',np.isin(np.arange(len(genes)),nearest_order[:20])),('top100',np.isin(np.arange(len(genes)),nearest_order[:100])),('near_expr',valid&(abs(ctrl-ctrl[ref])<np.log(4)).all(1))]:
            if mask.sum()==0:continue
            fold=np.exp(full)
            minfold=fold[mask].min(1)
            rows.append([tag,group,mask.sum(),fold[ref].min(),np.median(minfold),sum(minfold>=fold[ref].min()),*np.min(fold[ref]/np.median(fold[mask],0),keepdims=True)])
    dump(out/'glia388.tsv','panel selection other_genes target_min other_median_min other_ge min_fold_rel_panel_median',rows)
    dump(out/'near388.tsv','panel gene distance microglia_share microglia_FPKM min_fold',nearest)
if __name__=='__main__':
    out=Path(sys.argv[1]);analyze_regions(out);sensitivity(out)

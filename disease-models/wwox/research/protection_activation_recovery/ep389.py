"""Public mouse seizure comparisons. EP_DIR ENSEMBL92_GTF_GZ OUT. Read mapping by stable ID only."""
import gzip,sys,csv,hashlib,re
from collections import Counter,defaultdict
from pathlib import Path
import numpy as np
from immune388 import panels,dump,design,pinned
from itertools import combinations
genes='C3AR1 C3 VGF TREM2 GABBR1 GABBR2 CD33 PVALB GAD1 GAD2 SLC32A1 FOS ARC WWOX'.split()
denoms={'myeloid3':'AIF1 TYROBP CSF1R','myeloid':panels['myeloid'],'resident':panels['resident'],'phagocyte':panels['phagocyte'],'neuronal':panels['neuronal']}
panel=set(genes+' '.join(denoms.values()).split())
def metadata(path):
    meta={}
    for file in sorted(path.glob('*series_matrix*.gz')):
        acc=file.name[:9]
        with gzip.open(file,'rt')as f:
            a=[r for r in csv.reader(f,delimiter='\t') if r and r[0].startswith('!Sample_')]
        base={r[0][8:]:r[1:]for r in a}
        for j,title in enumerate(base['title']):
            tags=dict(r[j+1].split(': ',1)for r in a if r[0]=='!Sample_characteristics_ch1' and ': ' in r[j+1])
            if acc=='GSE213393':
                tag=title
                assert tag==base['description'][j]
                region='DG_'+tags['tissue'].split()[0]
                time=tags['time'].replace('Day ','d')
                case=tags['treatment']=='Kainate'
                assert tags['treatment']in ('Kainate','Saline') and tag.endswith(region[3])
            if acc=='GSE241219':
                region='CA1'
                tag=base['description'][j]
                time=tags['time']
                case='pilocarpine'in tags['treatment'].lower()
                assert case==(', treated,' in title) and (case or ', untreated,'in title)
            if acc=='GSE138100':
                if not title.endswith('_mRNA'):continue
                tag=title[:-5]
                if tag=='SRn_1':tag+='l'
                region='NeuN_'+tags['neun']
                time='24h'
                case=tags['treatment']=='Kainate'
                assert tag.startswith('K'if case else 'S') and tag[2]==tags['neun'][0]
            assert (acc,tag) not in meta
            meta[acc,tag]=(region,time,case)
    return meta
def annotation(gtf):
    assert hashlib.sha256(gtf.read_bytes()).hexdigest()=='2d60a8dd1ce98c88dbd4419f40044ecd55f0faa644d2da233683f827641d4b6b'
    mapping=defaultdict(set)
    with gzip.open(gtf,'rt')as f:
        for l in f:
            if '\tgene\t' not in l:continue
            g=re.search(r'gene_name "([^"]+)',l)
            if g:mapping[g[1].upper()].add(re.search('gene_id "([^"]+)',l)[1])
    assert mapping.pop('ITGAM')=={'ENSMUSG00000030786','ENSMUSG00000108596'}
    mapping['ITGAM']={'ENSMUSG00000030786'}
    assert all(len(mapping[k])==1 for k in panel),{k:mapping[k]for k in panel if len(mapping[k])!=1}
    return {k:next(iter(mapping[k]))for k in panel}
def series(path,mapping):
    for line in Path(__file__).with_suffix('.sha256').read_text().splitlines():
        h,f=line.split();assert hashlib.sha256((path/f).read_bytes()).hexdigest()==h
    meta=metadata(path)
    for f in sorted(path.glob('*gz')):
        if 'series_matrix'in f.name:continue
        acc=f.name[:9]
        with gzip.open(f,'rt')as s:
            r=csv.reader(s,delimiter='\t')
            tags=next(r)[1:];rows=list(r)
        a=np.array([v[1:]for v in rows],float)
        assert np.isfinite(a).all() and (a>=0).all()
        names=[v[0].split('.')[0]for v in rows]
        cnt=Counter(names)
        idx={v:i for i,v in enumerate(names) if cnt[v]==1}
        scale=a.sum(0)/1e6
        valid=(a>0).all(1);m=np.log(a[valid])
        med=np.exp(np.median(m-m.mean(1,keepdims=True),0))
        data={g:a[idx[stable]] for g,stable in mapping.items() if stable in idx}
        if 'ENSMUSG00000108596' in idx:
            data['ITGAM']=data['ITGAM']+a[idx['ENSMUSG00000108596']]
        assert 'C3AR1'in data
        group=defaultdict(list)
        for j,tag in enumerate(tags):
            region,time,case=meta.pop((acc,tag))
            group[region,time].append((j,case))
        for (reg,time),items in sorted(group.items()):
            if acc=='GSE241219' and time in ('6h','24h'):
                assert len(items)==3 and all(c for i,c in items)
                continue
            ix=np.array([i for i,c in items]);case=np.array([c for i,c in items])
            assert sum(case)==sum(~case) and sum(case) in (3,4)
            yield acc,reg,time,case,{g:v[ix]for g,v in data.items()},scale[ix],med[ix],sum(valid),[tags[i] for i in ix]
    assert not meta
def contrast(x,w):
    if not np.all(x>0):return [np.nan]*6
    y=np.log(x)
    omit=np.array([y[w&(np.arange(len(w))!=j)].mean()-y[~w&(np.arange(len(w))!=j)].mean()for j in range(len(w))])
    ways=np.array([np.isin(np.arange(len(w)),ix)for ix in combinations(range(len(w)),sum(w))])
    ranks=(ways/sum(w)-(~ways)/sum(~w))@y
    effect=y[w].mean()-y[~w].mean()
    return [np.exp(effect),np.exp(omit.min()),np.exp(omit.max()),sum(ranks>=effect-1e-10),sum(abs(ranks)>=abs(effect)-1e-10),len(ranks)]
def run(path,gtf,out):
    mapping=annotation(gtf)
    rows=[];missing=[];sides=defaultdict(dict)
    for acc,reg,time,w,d,scale,med,valid,names in series(path,mapping):
        missing.extend((acc,reg,time,g,mapping[g]) for g in sorted(panel-set(d)))
        ds={'CPM':scale,'size':med}
        for tag,group in denoms.items():
            keys=group.split()
            if all(g in d and min(d[g])>0 for g in keys):ds[tag]=np.exp(np.mean([np.log(d[g])for g in keys],axis=0))
        for g in genes:
            if g not in d:continue
            for tag,v in ds.items():
                x=d[g]/v
                rows.append([acc,reg,time,valid,g,mapping[g],tag,sum(~w),sum(w),d[g][~w].sum(),d[g][w].sum(),x[~w].mean(),x[w].mean(),*contrast(x,w)])
                if acc=='GSE213393':
                    sides[g,tag,time][reg]={nm[:-1]:(val,k)for nm,val,k in zip(names,x,w)}
    both=[]
    for (g,tag,time),d in sides.items():
        if len(d)<2:continue
        a,b=d['DG_Ipsilateral'],d['DG_Contralateral']
        assert set(a)==set(b)and all(a[i][1]==b[i][1] for i in a)
        if min(x[0]for x in b.values())<=0:continue
        both.append([g,tag,time,len(a),*contrast(np.array([a[i][0]/b[i][0]for i in a]),np.array([a[i][1]for i in a]))])
    dump(out/'ep389.tsv','source region time size_reference gene stable_id scale controls treated ctrl_sum treated_sum ctrl_mean treated_mean ratio omission_min omission_max ge abs_ge arrangements',rows)
    dump(out/'ipsi389.tsv','gene scale time pairs ratio omission_min omission_max ge abs_ge arrangements',both)
    dump(out/'absent389.tsv','source region time gene stable_id',missing)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))

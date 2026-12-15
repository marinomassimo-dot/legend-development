"""Descriptive cross-model transfer audit. Use local public GEO inputs. No network or ranking writes."""
import csv
import gzip
import hashlib
from collections import defaultdict
from itertools import product
from pathlib import Path
import re
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / 'arc_egr1_screen_20261214'
sys.path[:0] = [str(OLD), str(HERE.parents[4] / '.claude/skills/legend-gene-compass/scripts')]
import screen
from gene_compass import compare

# Nuclear subunit symbols, excluding assembly factors. NDUFA4 is grouped with IV.
SUB = {
    'I': 'NDUFA1 NDUFA2 NDUFA3 NDUFA5 NDUFA6 NDUFA7 NDUFA8 NDUFA9 NDUFA10 NDUFA11 NDUFA12 NDUFA13 NDUFAB1 NDUFB1 NDUFB2 NDUFB3 NDUFB4 NDUFB5 NDUFB6 NDUFB7 NDUFB8 NDUFB9 NDUFB10 NDUFB11 NDUFC1 NDUFC2 NDUFS1 NDUFS2 NDUFS3 NDUFS4 NDUFS5 NDUFS6 NDUFS7 NDUFS8 NDUFV1 NDUFV2 NDUFV3',
    'II': 'SDHA SDHB SDHC SDHD',
    'III': 'UQCRC1 UQCRC2 UQCRFS1 UQCRB UQCRQ UQCRH UQCR10 UQCR11 CYC1',
    'IV': 'NDUFA4 COX4I1 COX5A COX5B COX6A1 COX6B1 COX6C COX7A2 COX7B COX7C COX8A',
    'V': 'ATP5F1A ATP5F1B ATP5F1C ATP5F1D ATP5F1E ATP5MC1 ATP5MC2 ATP5MC3 ATP5ME ATP5MF ATP5MG ATP5PB ATP5PD ATP5PO',
    'channels': 'KCNA1 KCNA2 KCNB1 KCNJ10 SLC1A2 GAD1 PVALB',
    'fuel': 'PPARG PPARGC1A PRKAA1 PRKAA2 HK2 SLC2A1 LDHA MPC1 MPC2 RFK FLAD1 SLC52A2 SLC25A32',
    'plasticity': 'ARC EGR1 NPTX2'
}
ALIAS = dict(zip(SUB['V'].split(),'ATP5A1 ATP5B ATP5C1 ATP5D ATP5E ATP5G1 ATP5G2 ATP5G3 ATP5I ATP5J2 ATP5L ATP5F1 ATP5H ATP5O'.split(),strict=True))


def write(out, filename, records):
    with (out / filename).open('w',newline='') as f:
        writer=csv.DictWriter(f, fieldnames=records[0], delimiter='\t', lineterminator='\n')
        writer.writeheader()
        for row in records:
            writer.writerow({k:round(float(v),6) if isinstance(v,(float,np.floating)) else v for k,v in row.items()})


def anchors(files, out, paths):
    ref, = (files/'reference_ensembl_r92').glob('*.fa.gz')
    paths.append(ref)
    trans={}
    with gzip.open(ref, 'rt') as f:
        for line in f:
            if line.startswith('>') and (m:=re.search(r'gene_symbol:(\S+)',line)):
                trans[line[1:].split('.')[0]]=m[1].upper()
    rows,summary=[],[]
    for geo,wt,ko,n in [('156243','cwt','cko',(2,4)), ('158682','CRTX_S_Ctrl_','CRTX_S_KO_',(4,3)), ('158681','S_Ctrl_','S_KO_',(2,3))]:
        human=geo=='156243'
        path,=(files/'geo'/('GSE'+geo)).glob('*count_table.txt.gz' if human else '*TPM_Table.txt.gz')
        paths.append(path)
        offset=1 if human else 3
        with gzip.open(path,'rt') as f:
            names=next(f).rstrip().split('\t')[offset:]
            d=defaultdict(float)
            for line in f:
                r=line.rstrip().split('\t')
                g=r[0].upper() if human else trans.get(r[0].split('.')[0])
                if g:d[g]+=np.array(r[offset:],float)
        a,b=([i for i,name in enumerate(names) if name.startswith(prefix)] for prefix in (wt,ko))
        assert (len(a),len(b))==n
        denom=sum(d.values())/1e6 if human else 1
        for group,genes in SUB.items():
            kept=[]
            for g in genes.split():
                src=g if g in d else ALIAS.get(g,g)
                item=dict(geo='GSE'+geo,group=group,gene=g,symbol=src,reference='',mutant='',delta='',omit_min='',omit_max='',usable=0)
                if src in d:
                    x=d[src]/denom
                    y=np.log2(1+x)
                    def shift(i):
                        return y[[j for j in b if j!=i]].mean()-y[[j for j in a if j!=i]].mean()
                    variants=[shift(i) for i in a+b]
                    item.update(reference=x[a].mean(),mutant=x[b].mean(),delta=shift(None),omit_min=min(variants),omit_max=max(variants),usable=int(x[a+b].mean()>=1))
                    if item['usable']: kept.append(y)
                rows.append(item)
            z=np.stack(kept)
            def module(i):
                return np.median(z[:,[j for j in b if j!=i]].mean(1)-z[:,[j for j in a if j!=i]].mean(1))
            shifts=[module(i) for i in a+b]
            summary.append(dict(geo='GSE'+geo,group=group,n=len(kept),planned=len(genes.split()),lower=int(sum(z[:,b].mean(1)<z[:,a].mean(1))),median=module(None),omit_min=min(shifts),omit_max=max(shifts)))
    write(out,'anchors.tsv',rows)
    write(out,'modules.tsv',summary)


def transfer(folder, out, paths, signature):
    path=folder/'GSE208530_mouse.n35.COUNTS.txt.gz'
    paths.append(path)
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='aad5e89c334347defc069c1720f0597145653e4da3461054cfdd10e9740506d0'
    with gzip.open(path,'rt') as f:
        reader=csv.reader(f,delimiter='\t')
        names=next(reader)[3:]
        counts=defaultdict(float)
        for r in reader: counts[r[2].upper()]+=np.array(r[3:],float)
    denom=sum(counts.values())/1e6
    resp, splits=[],[]
    for region in ('COR','HIP'):
        groups=[[i for i,s in enumerate(names) if s.startswith(region+g+'_'+t)] for g in ('WT','KO') for t in ('V','P')]
        assert list(map(len,groups))==[2]*4
        wv,wp,kv,kp=groups
        take=sum(groups,[])
        genes=[g for g in signature if g in counts and (counts[g]/denom)[take].mean()>=1]
        loss=np.sign([signature[g] for g in genes])
        y=np.log2(1+np.stack([counts[g] for g in genes])/denom)
        for g in sorted(set(genes).union(*(s.split() for s in SUB.values()))):
            src=g if g in counts else ALIAS.get(g,g)
            if src not in counts:continue
            log=np.log2(1+counts[src]/denom)
            vals=[log[idx].mean() for idx in groups]
            res=compare(signature.get(g,0), *vals)
            if g not in genes:res['concordant']=''
            resp.append(dict(region=region,gene=g,signature=int(g in genes),**res))
        # Permute WWOX signs within expression deciles. Reselect for every permutation.
        rng=np.random.default_rng(20261215)
        perms=np.tile(loss,(1001,1))
        for band in np.array_split(np.argsort(y[:,take].mean(1),kind='stable'),10):
            perms[1:,band]=np.array([rng.permutation(loss[band]) for _ in range(1000)])
        for i,j in product((0,1), repeat=2):
            choose=y[:,kv[i]]-y[:,wv[j]]
            before=y[:,kv[1-i]]-y[:,wv[1-j]]
            after=y[:,kp].mean(1)-y[:,wv[1-j]]
            drift=y[:,wp].mean(1)-y[:,wv[1-j]]
            mask=(perms*choose>=.25)
            denom_n=mask.sum(1)
            assert min(denom_n)>0
            gain=np.abs(before)-np.abs(after)
            interaction=-(after-before-drift)
            stat=(mask*gain).sum(1)/denom_n
            select=mask[0]
            splits.append(dict(region=region,select_KO=names[kv[i]],select_WT=names[wv[j]],universe=len(genes),
                selected=denom_n[0],confirmed=sum((before*loss>0)&select),closer=sum((gain>0)&select),
                mean_gain=stat[0],null_median=np.median(stat[1:]),null_ge=int(sum(stat[1:]>=stat[0])),
                oriented_KO=np.mean(((before-after)*loss)[select]),oriented_WT=np.mean((-drift*loss)[select]),
                oriented_interaction=np.mean((interaction*loss)[select])))
    write(out,'transfer.tsv',resp)
    write(out,'splits.tsv',splits)


def healthy(folder,out,paths,signature):
    ids,names,_,veh,*_=screen.load(folder)
    path=folder/'GSE110256_combined.count.txt.gz'
    paths.extend([path,folder/'GSE110256_series_matrix.txt.gz'])
    it=screen.data(path,screen.COUNTS)
    assert next(it)[8:]==ids
    counts=defaultdict(float)
    total=np.zeros(len(ids))
    for row in it:
        g=row[3].upper()
        x=np.array(row[8:],float)
        total+=x
        if g in signature:counts[g]+=x
    values={g:1e6*x/total for g,x in counts.items()}
    select=[g for g,x in values.items() if np.median(x[veh])>=1]
    y=np.log2(1+np.stack([values[g] for g in select]))
    low=np.array([signature[g]<0 for g in select])
    def change(j):
        z=y-np.median(y[:,[k for k in veh if k!=j]],axis=1)[:,None]
        return z[low].mean(0)-z[~low].mean(0)
    active=[i for i in range(len(ids)) if i not in veh]
    v=change(None)
    sens=np.stack([change(j) for j in veh])
    rows=[dict(drug=names[i],low=sum(low),high=sum(~low),contrast=v[i],omit_min=sens[:,i].min(),omit_max=sens[:,i].max(),
               higher_or_equal=sum(v[active]>=v[i])) for i in active]
    write(out,'healthy.tsv',rows)


def cells(files,out,paths):
    # Exploratory localization after seeing bulk heterogeneity. Pools, no animal tests.
    sys.path.insert(0,str(HERE.parent/'ganaxolone_20261123'))
    from analyze import assigned_nuclei
    genes='Kcna1 Kcna2 Ndufs4 Pparg Ppargc1a Arc Egr1 Nptx2 Rfk Flad1'.split()
    paths.extend(sorted((files/'geo/GSE158684').glob('*_filtered_*.gz')))
    rows=[]
    for arm,group,depth,counts in assigned_nuclei(files,[],[],genes):
        for gene in genes:
            if gene in counts and depth.sum():
                vals=counts[gene]
                rows.append(dict(arm=arm,group=group,gene=gene,nuclei=len(depth),
                    positive=int(np.count_nonzero(vals)),umi=int(vals.sum()),
                    depth=int(depth.sum()),cpm=1e6*vals.sum()/depth.sum()))
    write(out,'pools.tsv',rows)


def main(files, cortex, disease, out):
    out.mkdir(exist_ok=True,parents=True)
    path=OLD/'extension13/signature.tsv'
    with path.open() as file:
        signature={r['gene']:float(r['org']) for r in csv.DictReader(file,delimiter='\t')}
    paths=[path]
    anchors(files,out,paths)
    transfer(disease,out,paths,signature)
    healthy(cortex,out,paths,signature)
    cells(files,out,paths)
    (out/'inputs.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in paths))


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))

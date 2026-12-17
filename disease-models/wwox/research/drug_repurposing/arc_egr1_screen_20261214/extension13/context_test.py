"""Exploratory test of context dependence in GSE208530. No cross-disease efficacy prediction."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import sys
import re
import gzip

import numpy as np
from compare import screen, MARKERS, tab


def anchor(files):
    trans = {}
    with gzip.open(next((files/'reference_ensembl_r92').glob('*.fa.gz')),'rt') as f:
        for line in f:
            if line.startswith('>'):
                m=re.search(r'gene_symbol:(\S+)',line)
                if m: trans[line[1:].split('.')[0]]=m[1].upper()
    result=[]
    for accession,wt,ko in [('GSE156243','cwt','cko'),('GSE158682','CRTX_S_Ctrl_','CRTX_S_KO_')]:
        human=accession=='GSE156243'
        path,=(files/'geo'/accession).glob('*count_table.txt.gz' if human else '*TPM_Table.txt.gz')
        offset=1 if human else 3
        with gzip.open(path,'rt') as f:
            names=next(f).rstrip().split('\t')[offset:]
            d=defaultdict(float)
            for line in f:
                r=line.rstrip().split('\t')
                g=r[0].upper() if human else trans.get(r[0].split('.')[0])
                if g:d[g]+=np.array(r[offset:],float)
        a=[i for i,n in enumerate(names) if n.startswith(ko)]
        b=[i for i,n in enumerate(names) if n.startswith(wt)]
        assert (len(a),len(b))==((4,2) if human else (3,4))
        x=np.stack(list(d.values()))
        if human:x=1e6*x/x.sum(axis=0)
        y=np.log2(1+x)
        def delta(i):
            return y[:,[j for j in a if j!=i]].mean(1)-y[:,[j for j in b if j!=i]].mean(1)
        leave=np.stack([delta(i) for i in a+b])
        use=(x[:,a+b].mean(1)>=1)&(leave.min(0)*leave.max(0)>0)
        result.append({g:v for g,v,keep in zip(d,delta(None),use) if keep})
    return result


def run(files,out):
    org,ctx=anchor(files)
    rows=tab('GSE208530_mouse*COUN*')
    names=next(rows)[3:]
    counts=defaultdict(float)
    for r in rows:counts[r[2].upper()]+=np.array(r[3:],float)
    raw=np.stack(list(counts.values()))
    cpm=raw*1e6/raw.sum(0)
    present=raw[(raw>0).all(1)]
    sf=np.median(present/np.exp(np.mean(np.log(present),1))[:,None],0)
    alt=raw*1e6/(sf/np.median(sf)*np.median(raw.sum(0)))
    idx={g:i for i,g in enumerate(counts)}
    genes=sorted(set(org)&set(ctx)&set(idx)-MARKERS-{'WWOX'})
    signature=[dict(gene=g,org=org[g],cortex=ctx[g]) for g in genes
               if org[g]*ctx[g]>0 and min(abs(org[g]),abs(ctx[g]))>=.25]
    marker_rows, sets, randomization=[],[],[]
    for region in ('COR','HIP'):
        def select(genotype,tx):
            return [j for j,n in enumerate(names) if n.startswith(region+genotype+'_'+tx)]
        groups=[select(k,t) for k in ('WT','KO') for t in ('V','P')]
        assert list(map(len,groups))==[2,2,2,2]
        wv,wp,kv,kp=groups
        take=sum(groups,[])
        for name,signal in [('CPM',cpm),('ratio',alt)]:
            y=np.log2(1+signal)
            def stats(z,omit=None):
                a,b,c,d=[z[[i for i in group if i!=omit]].mean() for group in groups]
                return dict(baseline=c-a,WT_response=b-a,KO_response=d-c,interaction=(d-c)-(b-a),
                            residual_WT_vehicle=d-a,residual_WT_exposed=d-b,
                            closer_to_WT_vehicle=int(abs(d-a)<abs(c-a)))
            def bounds(z):
                variants=[stats(z,i) for i in take]
                return dict(**stats(z),min_interaction=min(x['interaction'] for x in variants),
                            max_interaction=max(x['interaction'] for x in variants),
                            closer_omits=sum(x['closer_to_WT_vehicle'] for x in variants))
            panel={g:y[idx[g]] for g in screen.TARGETS}
            panel.update({k:y[[idx[g] for g in gs.split()]].mean(0) for k,gs in screen.PANELS.items()})
            for g,z in panel.items():
                marker_rows.append(dict(region=region,normalization=name,marker=g,**bounds(z)))
            for threshold in (.25,.5):
                down,up=[[idx[r['gene']] for r in signature if r['org']*s>=threshold and
                        r['cortex']*s>=threshold and cpm[idx[r['gene']],take].mean()>=1] for s in (-1,1)]
                z=y[down].mean(0)-y[up].mean(0)
                sets.append(dict(region=region,normalization=name,min_shift=threshold,
                                 WWOX_down=len(down),WWOX_up=len(up),**bounds(z)))
            # Label rank across the six possible pairs in each genotype.
            # Exchangeability is unknown. This is a resolution check, not an inferential p-value.
            a=panel['ARC'];e=panel['EGR1']
            for title,z in [('ARC_EGR1',(a+e)/2),('relative_to_IEG',(a+e)/2-panel['other_IEG'])]:
                def options(group):
                    return [z[list(t)].mean()-z[sorted(set(group)-set(t))].mean() for t in combinations(group,2)]
                diff=np.subtract.outer(options(kv+kp),options(wv+wp))
                obs=stats(z)['interaction']
                randomization.append(dict(region=region,normalization=name,readout=title,
                    interaction=obs,assignments=diff.size,at_least_observed=int((diff>=obs-1e-10).sum()),
                    absolute_at_least_observed=int((np.abs(diff)>=abs(obs)-1e-10).sum())))
    out.mkdir(exist_ok=True,parents=True)
    for f,r in [('pioglitazone',marker_rows),('background',sets),('signature',signature),('resolution',randomization)]:
        screen.write(out,f,r)


if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))

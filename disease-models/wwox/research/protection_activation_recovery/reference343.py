"""Audit public L1000 metadata. Give input directory and output directory.
Read the six GEO supplementary files named in reference343.sha512.
"""
import csv
import gzip
import hashlib
from collections import Counter
import sys
from pathlib import Path


def read(path):
    with gzip.open(path,'rt',encoding='utf-8') as f:
        yield from csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE)


def write(path,header,rows):
    with path.open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def run(cache,out):
    inputs=Path(__file__).with_suffix('.sha512').read_text().splitlines()
    for line in inputs:
        h,f=line.split()
        assert hashlib.sha512((cache/f).read_bytes()).hexdigest()==h
    rows=[]
    keys={}
    for geo in ('GSE92742','GSE70138'):
        def fileset(kind):
            f,=(cache/name.split()[1] for name in inputs if geo+'_Broad_LINCS_'+kind+'_info' in name)
            return read(f)
        valid=keys[geo]={}
        for r in fileset('pert'):
            if r['pert_type']=='trt_cp' and len(r['inchi_key'])==27:
                valid.setdefault(r['pert_iname'],set()).add(r['inchi_key'])
        pert={r['pert_id']:(r['pert_iname'],r['inchi_key']) for r in fileset('pert')
              if r['pert_iname'] in {'acetylcysteine','sulforaphane','glucosamine'}}
        counts=Counter()
        ids=set()
        for r in fileset('sig'):
            k=r['pert_id']
            if k in pert:
                assert r['sig_id'] not in ids and r['pert_type']=='trt_cp'
                ids.add(r['sig_id'])
                counts[(geo,*pert[k],k,r['cell_id'],r['pert_itime'],r['pert_idose'])]+=1
        rows.extend([*c,n] for c,n in sorted(counts.items()))
    write(out/'reference343.tsv','series name key id cell time dose signatures',rows)
    x,y=keys.values()
    shared=set(x)&set(y)
    def overlap(a,b):
        if a & b:
            return 'full_key_shared'
        if {s[:14] for s in a}&{s[:14] for s in b}:
            return 'connectivity_only'
        return 'no_connectivity_in_common'
    c=Counter(overlap(x[t],y[t]) for t in shared)
    write(out/'identity343.tsv','rule names',sorted(c.items()))
    # Both files share a digest. Direct landmarks and inferred categories are disjoint here.
    info={r['pr_gene_symbol']:(int(r['pr_is_lm']),int(r['pr_is_bing'])) for r in fileset('gene')}
    # The release used the previous symbol of OGA (Entrez 10724).
    info['OGA']=info['MGEA5']
    groups={'Kv':' '.join('KCN'+c+str(i+1) for c,n in zip('ABCDFGHQSV',[10,2,4,3,1,4,8,5,3,2]) for i in range(n) if c!='A' or i+1 not in (8,9)),
            'redox':'NFE2L2 KEAP1 HMOX1 NQO1 GCLC GCLM GSS GSR GPX1 GPX4 SLC7A11 TXNRD1 G6PD PGD',
            'inhibition':'GAD1 GAD2 SLC32A1 SLC12A5 GABRA1 GABRA2 GABRB1 GABRB2 GABRB3 PVALB',
            'matrix':'HAS1 HAS2 HAS3 ACAN HAPLN1 HAPLN4 TNR BCAN NCAN VCAN OGT OGA'}
    records=[]
    for group,genes in groups.items():
        for g in genes.split():
            lm,b=info.get(g,(0,0))
            call='landmark' if lm else ('BING_inferred' if b else ('other_inferred' if g in info else 'absent'))
            records.append([group,g,call])
    write(out/'coverage343.tsv','panel symbol type',records)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))

"""Reanalyse pinned aggregate public expression data for reviews 25 through 34."""
import csv
from itertools import combinations
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import numpy as np
import astrostate
import relay
from pv_transfer import save

GENES = ('GATM GAMT SLC22A15 SLC6A8 CKMT1 CKB NAMPT NMNAT1 NMNAT2 SARM1 NMRK1 '
         'GCLC GCLM GSS SLC1A1 SLC7A11 GSR GPX4 NFE2L2 NQO1 HMOX1 AIFM2 '
         'SLC52A2 SLC52A3 RFK FLAD1 NQO2 COQ4 COQ9 SLC23A2 TTPA SEC14L2 '
         'MPC1 MPC2 PDHA1 LDHB BSG GJC2 GJA1 SLC16A1 SLC16A7 KCNJ10 '
         'SLC12A5 SLC12A2 ATP1A3 GAD1 GAD2 SLC32A1 PVALB KCNC1 KCNC2 '
         'GRIA1 GRIA2 OXCT1 BDH1 ACAT1 NNT SIRT3').split()
PANELS = ['raw','MYRF MAG MOG','PLP1 MBP CNP','ALDH1L1 SOX9 HEPACAM',
          'SYN1 SNAP25 SYT1 MAP2','GAD1 GAD2 SLC32A1','SDHA MDH2 VDAC1 TOMM20 NDUFS1']
TESTS = {'GAMT':'MYRF MAG MOG','GATM':'MYRF MAG MOG','SLC22A15':'MYRF MAG MOG',
         'SLC16A1':'MYRF MAG MOG','SLC6A8':'SYN1 SNAP25 SYT1 MAP2',
         'CKB':'ALDH1L1 SOX9 HEPACAM','CKMT1':'SYN1 SNAP25 SYT1 MAP2',
         'GCLM':'GCLC','GSS':'GCLC','SLC12A5':'SYN1 SNAP25 SYT1 MAP2',
         'NAMPT':'SYN1 SNAP25 SYT1 MAP2','NMNAT2':'SYN1 SNAP25 SYT1 MAP2',
         'MPC1':'MPC2','BDH1':'MPC1','OXCT1':'MPC1','ACAT1':'MPC1',
         'RFK':'FLAD1','AIFM2':'GPX4','SLC23A2':'SYN1 SNAP25 SYT1 MAP2'}
EXTRA = ['GCLC','MPC2','MPC1','FLAD1','GPX4','SLC6A8','GJC2']


def permutations(paths,out):
    import gzip, re
    from collections import defaultdict
    ref = {}
    with gzip.open(next(p for p in paths if p.name.endswith('.fa.gz')), 'rt') as stream:
        for line in stream:
            if line.startswith('>') and 'transcript_biotype:protein_coding ' in line:
                g = re.search(r'gene_symbol:(\S+)',line)
                if g:
                    ref[line[1:].split('.')[0]] = g[1].upper()
    rows = []
    for study,c,k in [('GSE158681','S_Ctrl_','S_KO_'),('GSE158682','CRTX_S_Ctrl_','CRTX_S_KO_'),
                      ('GSE156243','cwt','cko')]:
        start = 1 if study=='GSE156243' else 3
        with gzip.open(next(p for p in paths if p.name.startswith(study)),'rt') as f:
            table = csv.reader(f,delimiter='\t')
            header = next(table)[start:]
            take = [i for i,n in enumerate(header) if n.startswith((c,k))]
            loss = np.array([header[i].startswith(k) for i in take])
            x = defaultdict(lambda:np.zeros(len(take)))
            for row in table:
                gene = row[0] if start==1 else ref.get(row[0].split('.')[0])
                if gene:
                    x[gene] += np.array([float(row[i+start]) for i in take])
        assignments = np.array([np.isin(np.arange(len(loss)),a)
                                for a in combinations(range(len(loss)),int(loss.sum()))])
        for g,panel in TESTS.items():
            vectors = np.array([x[t] for t in [g]+panel.split()])
            if vectors.min()<=0:
                rows.append([study,g,panel,'NA','NA',len(assignments)])
                continue
            z = np.log2(vectors[0])-np.log2(vectors[1:]).mean(0)
            def diff(a):
                return z[a].mean()-z[~a].mean()
            obs = diff(loss)
            n = sum(abs(diff(a))>=abs(obs)-1e-10 for a in assignments)
            rows.append([study,g,panel,2**obs,n,len(assignments)])
    save(out/'reserve_randomization.tsv','study gene reference fold as_extreme assignments',rows)


if __name__ == '__main__':
    out = Path(sys.argv[1])
    probe = 'OLIG1 PDGFRA CSPG4 VCAN'.split()+relay.STAGE
    astrostate.PANEL = sorted(set(astrostate.PANEL+GENES+probe))
    r, paths, depth, x, arm = astrostate.read()
    with TemporaryDirectory(dir=out) as tmp:
        tmp=Path(tmp)
        relay.GENES = sorted(set(GENES)&x.keys())
        relay.nuclei(r,depth,x,arm,tmp)
        (tmp/'relay_nuclei.tsv').replace(out/'reserve_gates.tsv')
        relay.GENES = GENES
        relay.REFS = PANELS+EXTRA
        relay.tissue(paths,tmp)
        (tmp/'relay_tissue.tsv').replace(out/'reserve_bulk.tsv')
    permutations(paths,out)
    with (out/'reserve_bulk.tsv').open() as source:
        tab = {(r['study'],r['gene'],r['reference']):r for r in csv.DictReader(source,delimiter='\t')
               if r['control_prefix'] in ('S_Ctrl_','CRTX_S_Ctrl_','cwt')}
    with (out/'reserve_randomization.tsv').open() as source:
        for r in csv.DictReader(source,delimiter='\t'):
            assert tab[r['study'],r['gene'],r['reference']]['fold']==r['fold']

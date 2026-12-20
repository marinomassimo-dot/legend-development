"""Descriptive untreated RNA contrasts. Supply the verified LEGEND input tree."""
import csv
from itertools import islice
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent/'gene_compass_discovery_20261216'),
                str(HERE.parents[4]/'.claude/skills/legend-gene-compass/scripts'),
                str(HERE.parent/'arc_egr1_screen_20261214'),str(HERE.parent)]
from transfer import wwox
from redox_balance_20261216 import replay as nuclei

TARGETS = 'Nt5e Alpl Pigt Slc52a2 Rfk Flad1 Pnpo Pdxk Pdxp Plpbp Gsr Ckb Slc6a8'.split()
NEURONAL = 'TUBB3 MAP2 RBFOX3 SYN1 SLC17A7'.split()


def bulk(files):
    writer = csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
    writer.writerow('model gene ref_n ko_n ref_mean ko_mean delta_log2p1 omit_min omit_max stable direct_log2 vs_neuronal'.split())
    for model,_,mat,(a,b),_ in islice(wwox(files,None),5):
        def difference(vec,drop=None):
            return np.mean([vec[i] for i in b if i!=drop])-np.mean([vec[i] for i in a if i!=drop])
        reference = np.mean([np.log2(1+mat[g]) for g in NEURONAL],axis=0)
        out = {}
        for gene in TARGETS:
            symbol = gene.upper()
            assert symbol in mat, (model,symbol)
            q = mat[symbol]
            out[symbol] = (q[a].mean(),q[b].mean(),np.log2(1+q),
                           np.log2(q) if np.all(q>0) else None)
        for key,x,y in [('PNPO_over_PDXK','PNPO','PDXK'),('FLAD1_over_RFK','FLAD1','RFK')]:
            r,s = out[x],out[y]
            out[key] = (None,None,r[2]-s[2],r[3]-s[3] if r[3] is not None and s[3] is not None else None)
        fmt = lambda x:'NA' if x is None else f'{x:.5f}'
        for key,(c,k,v,u) in out.items():
            drop = [difference(v,i) for i in a+b]
            writer.writerow([model,key,len(a),len(b),fmt(c),fmt(k),fmt(difference(v)),
                             fmt(min(drop)),fmt(max(drop)),int(min(drop)*max(drop)>0),
                             fmt(difference(u)) if u is not None else 'NA',
                             fmt(difference(v-reference)) if c is not None else 'NA'])


def pooled(files):
    # The existing module's input panel is configured only for this process.
    nuclei.PANEL = TARGETS
    nuclei.EXCLUDE.update(TARGETS)
    names,ctrl = nuclei.load(files,'ctrl')
    other,ko = nuclei.load(files,'ko')
    assert names == other
    arms = [ctrl,ko]
    markers,scores = nuclei.classes(arms,False)
    writer = csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
    writer.writerow('class mode gene ref_n ko_n weight ref_umi ko_umi ref_cpm ko_cpm ref_detection_pct ko_detection_pct delta_log2p1 both_ge20'.split())
    for mode in ('primary','fine','depth','two'):
        for kind in range(3):
            for row in nuclei.compare(arms,markers,scores,names,kind,mode):
                writer.writerow(row[:13]+[row[17]])


if __name__ == '__main__':
    {'bulk':bulk,'nuclei':pooled}[sys.argv[1]](Path(sys.argv[2]))

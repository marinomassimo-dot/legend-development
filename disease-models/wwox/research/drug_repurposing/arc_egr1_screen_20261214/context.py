"""Recheck the three disease markers and a post-screen angiotensin hypothesis."""
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'ganaxolone_20261123'))
from analyze import load_target, reference, tsv, assigned_nuclei

GENES = 'Arc Egr1 Nptx2 Agt Ace Ace2 Agtr1a Agtr1b Agtr2 Ren1 Bdkrb2 Gfap Aqp4 Aldh1l1 Slc1a3 Vim Fabp7 Hopx'.split()
GLIA = GENES[-7:]
MODELS = [('GSE156243','cwt','cko'), ('GSE158682','CRTX_S_Ctrl_','CRTX_S_KO_'), ('GSE158681','S_Ctrl_','S_KO_')]


def recheck(files, output):
    output.mkdir(exist_ok=True, parents=True)
    symbols, _ = reference(files)
    bulk, relative, pools, individual = [], [], [], []
    for study, ref, case in MODELS:
        human = study == 'GSE156243'
        path, = (files/'geo'/study).glob('*count_table.txt.gz' if human else '*TPM_Table.txt.gz')
        chosen = [g.upper() for g in GENES if g not in ('Agtr1a','Agtr1b','Ren1')] + ['AGTR1','REN'] if human else GENES
        labels, x = load_target(path, chosen, None if human else symbols)
        a = [i for i, s in enumerate(labels) if s.startswith(case)]
        b = [i for i, s in enumerate(labels) if s.startswith(ref)]
        if (len(a),len(b)) != {'GSE156243':(4,2),'GSE158682':(3,4),'GSE158681':(3,2)}[study]:
            raise ValueError(study)
        def delta(y):
            def effect(j):
                return y[[i for i in a if i != j]].mean()-y[[i for i in b if i != j]].mean()
            omit = [effect(j) for j in a+b]
            return [round(float(i),6) for i in [effect(None),min(omit),max(omit)]]
        for g in chosen:
            if g in x:
                for i in b+a:
                    individual.append([study, labels[i], g, 'CPM' if human else 'TPM', round(float(x[g][i]), 6)])
                bulk.append([study,g,len(b),len(a),round(float(x[g][b].mean()),6),
                             round(float(x[g][a].mean()),6),*delta(np.log2(1+x[g]))])
        for marker in GLIA:
            m = marker.upper() if human else marker
            relative.append([study,m,*delta(np.log2(1+x['AGT' if human else 'Agt'])-np.log2(1+x[m]))])
    for arm, cell, depth, counts in assigned_nuclei(files, [], [], GENES[:11]):
        for g in GENES[:11]:
            if g in counts:
                n = counts[g]
                pools.append([arm,cell,g,len(n),int(n.sum()),int(np.count_nonzero(n)),int(depth.sum()),
                              round(float(n.sum()*1e6/depth.sum()),4)])
    tsv(output/'libraries.tsv','GEO library gene unit abundance'.split(),individual)
    tsv(output/'disease.tsv','GEO gene reference_n KO_n ref_mean KO_mean delta omit_min omit_max'.split(),bulk)
    tsv(output/'agt_relative.tsv','GEO marker AGT_minus_marker omit_min omit_max'.split(),relative)
    tsv(output/'nuclei.tsv','arm cell gene nuclei UMI positive total_UMI CPM'.split(),pools)


if __name__ == '__main__':
    recheck(Path(sys.argv[1]),Path(sys.argv[2]))

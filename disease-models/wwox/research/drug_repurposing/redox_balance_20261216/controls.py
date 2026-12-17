"""Post hoc check using fixed UMI depth and all retained nuclei."""
from pathlib import Path
import math
import csv
import sys
import numpy as np
from replay import load, classes, HERE

GENES = ["Gclc","Gss","Gsr","Coq4","Coq9"]
files = Path(sys.argv[1])
arms = [load(files,a)[1] for a in ("ctrl","ko")]
labels,scores = classes(arms, False)
with (HERE/"controls.tsv").open("w") as f:
    wr = csv.writer(f,delimiter="\t",lineterminator="\n")
    wr.writerow("group arm gene nuclei total_UMI gene_UMI pooled_CPM detection500_pct".split())
    for arm,(d,g,*_),s in zip(("ctrl","ko"),arms,scores):
        for i,k in enumerate("exc inh astro microglia OPC COP NFOL MFOL MOL all".split()):
            use = d>=500
            if k!="all":
                use &= (s.argmax(1)==i)&(s.max(1)>=.2)
            for gene in GENES:
                depth,y = d[use],g[gene][use]
                det = [1-math.prod((n-500-j)/(n-j) for j in range(c)) if c<=n-500 else 1.
                       for n,c in zip(map(int,depth),map(int,y))]
                wr.writerow([k,arm,gene,len(y),int(depth.sum()),int(y.sum()),
                             round(1e6*y.sum()/depth.sum(),5),round(100*np.mean(det),5)])

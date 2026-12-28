"""Descriptive mean-parameter curves from PMID 18167356, Table 1."""
from statecell import save
from pathlib import Path
import sys
rows=[]
for gene,V,K,v,k in [('EAAC1',11.41,152.4,5.393,75.21),('GLT1',17.43,211.7,5.554,82.24)]:
    for s in (1,5,10,30,50,100,500,1000,1500):
        ctrl=V*s/(K+s)
        alt=v*s/(k+s)
        rows.append([gene,s,ctrl,alt,alt/ctrl,(v/k)/(V/K),v/V])
save(Path(sys.argv[1])/'kin156.tsv','carrier glutamate_uM baseline cotransfection ratio limiting_low limiting_high',rows)

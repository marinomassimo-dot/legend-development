"""Reproduce the dimensionless Hill sensitivity of published hNaV1.6 assays, PMID 35037706.
Read Table 1 and curve definition. No cellular or clinical exposure model.
"""
from pathlib import Path
import sys
from interaction249 import dump
def run(out):
    # Table 1, same substance and channel, different preparations and assay conditions.
    rows=[]
    for tag,m,k,h in [('rest',1,8472,1.0),('use_10Hz',.75,271,1.3),('voltage',1,317,1.0)]:
        for response in [.1,.25,.375,.5,.65]:
            p=(response/(1-response))**(1/1.2)
            v=(k/141)*(response/(m-response))**(1/h)
            peak=m/(1+(k/(141*p))**h)
            rows.append([tag,response,k/141,v/p,peak])
    dump(out/'window294.tsv','peak_assay persistent_fraction relative_midpoint relative_equal_absolute peak_at_persistent_fraction',rows)
if __name__=='__main__':run(Path(sys.argv[1]))

"""Reaction sensitivity. Figure 2d, PMID 36493513, pH 7.4. No inference of exposure."""
import math,sys
from pathlib import Path
from pv_transfer import save
rows=[]
for compound,rate in [('DMF',.52),('MMF',.007)]:
    for nominal in [1,9.26,10,10.1]:
        for seconds in (60,3600):
            rows.append([compound,rate,nominal,seconds,-100*math.expm1(-rate*seconds*nominal*1e-6)])
save(Path(sys.argv[1])/'cycle76_rates.tsv','substrate rate_M_inv_s_inv assumed_free_NAC_uM seconds modeled_loss_percent',rows)

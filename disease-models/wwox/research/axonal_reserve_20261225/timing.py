"""Descriptive plot read-off. Timing and missing arms preclude a formal interaction estimate."""
from pathlib import Path
import sys
from pv_transfer import save

# Approximate means visually read from the 2019 replacement, Fig. 2A.
# Reference, status + vehicle, NAC, SFN, staged pair.
bars={'GSH':(28,8.2,21.5,18.1,27.4),
      'GSSG':(.08,.28,.19,.23,.15),
      'GSSG_per_GSH':(.0025,.035,.009,.013,.0057)}
rows=[]
for g,(r,v,n,s,b) in bars.items():
    direction=1 if r>v else -1
    best=max(s,n) if direction>0 else min(s,n)
    # Counterfactual scales only, assuming aligned times for illustration.
    raw=n+s-v
    bounded=r+(n-r)*(s-r)/(v-r)
    rows.append([g,r,v,n,s,b,(b-v)/(r-v),direction*(b-best),raw,bounded,
                 direction*(b-raw),direction*(b-bounded)])
save(Path(sys.argv[1])/'timing_scales.tsv',
     'readout sham vehicle NAC SFN staged fraction_to_sham gap_to_best_single raw_additive independent_gap_closure gain_over_raw gain_over_gap',rows)

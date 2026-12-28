"""Descriptive ratios and within-pair covariance sensitivity. No reconstruction of individual measurements."""
from statecell import save,Path,sys
import math
def run(out):
    rows=[]
    for a,b,name,ref in [(.15,.27,'ECS_fraction',43153515),(24.5,9.2,'tonic_pA',43153515),
                         (.14,.32,'initial_mEPSC_Hz',35936495),(92,88,'paired_percent_baseline',35059716)]:
        rows.append([ref,name,a,b,b/a,a/b])
    save(out/'volume169.tsv','pmid result first second second_over_first first_over_second',rows)
    # Conditional on SEM, same 9 units, and a paired t comparison. No assumption about actual covariance.
    rows=[]
    for i in [-1,0,.25,.5,.75,.9,.95,1]:
        se=math.sqrt(5**2+4**2-2*i*5*4)
        rows.append([i,4,se,4-2.306*se,4+2.306*se])
    save(out/'paired169.tsv','assumed_r first_minus_second_pp SE_pp lower95_pp upper95_pp',rows)
if __name__=='__main__':run(Path(sys.argv[1]))

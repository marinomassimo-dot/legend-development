"""Second-order cell-free sink sensitivity. No fitted tissue parameters."""
from statecell import save,Path,sys
import math
def run(out):
    # Reported t statistic at 1 h in PMID 39193789 Fig 6. Alternative df shown only as a check.
    t=2.813
    theta=math.atan(t/math.sqrt(3))
    z=t/math.sqrt(6+t*t)
    save(out/'pdht168.tsv','df statistic two_sided_p',[
        [3,t,1-(2*theta+math.sin(2*theta))/math.pi],
        [6,t,1-(z-2*z**3/3+z**5/5)/(1-2/3+1/5)]])
    rows=[]
    for p in (150,1000,3000):
        for h in (1,50):
            for k in (2.162,2.360,2.558):
                # dH/dt = -k H P and P-H stays constant when the reaction is 1:1
                def sec(f):
                    return math.log((p-h+h*f)/(p*f))/((p-h)*1e-6*k)
                rows.append([p,h,k,sec(.5)/60,sec(.05)/60])
    save(out/'sink168.tsv','pyruvate_uM H2O2_uM k_per_M_s half_min t95_min',rows)
if __name__=='__main__':run(Path(sys.argv[1]))

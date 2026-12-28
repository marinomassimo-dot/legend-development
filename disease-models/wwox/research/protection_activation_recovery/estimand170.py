"""Descriptive effects on different scales in PMID 43153515. Independence is a sensitivity only."""
import math,sys
from pathlib import Path
from statecell import save
def run(out):
    rows=[]
    for group,(a,x,n),(b,y,m) in [('vehicle',(24.5,19.8,12),(9.2,9.3,14)),('nipecotic',(285,69,11),(207,96,11))]:
        rows.append([group,a,b,b-a,b/a,math.sqrt(x*x/n+y*y/m),math.sqrt((x/a)**2/n+(y/b)**2/m)])
    save(out/'estimand170.tsv','context normal_pA hyper_pA delta_pA fold se_diff se_log_fold',rows)
    a,b=rows
    d=b[3]-a[3]
    x=b[4]/a[4]
    m=math.sqrt(b[5]**2+a[5]**2)
    s=math.sqrt(b[6]**2+a[6]**2)
    save(out/'contrast170.tsv','scale contrast low high',[
        ['absolute_pA',d,d-1.96*m,d+1.96*m],['multiplicative',x,x*math.exp(-1.96*s),x*math.exp(1.96*s)]])
if __name__=='__main__':run(Path(sys.argv[1]))

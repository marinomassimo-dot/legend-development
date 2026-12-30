"""Illustrate why the best contrast depends on the state at train end.
Chen et al. PMID 28099850 Figs. 6F and H. Ratios and taus from different summaries.
"""
from pathlib import Path
from math import log,exp
import sys
from links import save
def main(o):
 rows=[]
 for kind,d2,d1 in [('same_end',.44,.44),('reported_ends',.44,.79)]:
    a,b=2.17,4.89
    peak=max(0,log(d2*b/(d1*a))/(1/a-1/b))
    for label,t in [('last',0),('200ms',.2),('1s',1),('3s',3),('5s',5),('max_gap',peak)]:
        u,v=1-d2*exp(-t/a),1-d1*exp(-t/b)
        rows.append([kind,label,t,u,v,u-v,v/u,1-exp(-t/a),1-exp(-t/b)])
 save(o/'return_window.tsv','initial time seconds syt2 syt1 gap min_first_ratio regained2 regained1',rows)
if __name__=='__main__':main(Path(sys.argv[1]))

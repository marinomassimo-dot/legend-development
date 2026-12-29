"""Minimum redistribution of Grin1 RNA implied by a fixed reference.
Two junctions of the same gene. Run python3 move182.py RESULTS.
"""
import numpy as np
from itertools import permutations,combinations,product
from iso181 import write_table,Path,sys,csv

def fit(points,a):
    # A two-dimensional convex combination needs at most three points.
    for tri in combinations(points,3):
        try:
            if min(np.linalg.solve(np.vstack((np.array(tri).T,np.ones(3))),[*a,1]))>=-1e-8:return 1
        except np.linalg.LinAlgError:pass
    return 0
def moves(points,v):
    # Decompose a change into directed transfers. Minimize total mass,
    # attained on a vertex with at most two nonzero transfers.
    pairs=[p-q for p,q in permutations(points,2)]
    best=np.inf
    for a,b in combinations(pairs,2):
        try:
            x=np.linalg.solve(np.column_stack((a,b)),v)
        except np.linalg.LinAlgError:continue
        if min(x)>=-1e-9:best=min(best,sum(x))
    return best
def parse(x):
    with open(x) as f:return list(csv.DictReader(f,delimiter='\t'))
def run(out):
    vals=parse(Path(__file__).parent/'iso181.tsv')
    ref=parse(out/'visual182.tsv')
    save=[]
    for area in ('HPC','CTX'):
        for method in ('TPM','mass_proxy'):
            p={i['feature']:i for i in vals if i['region']==area and i['deletion']=='S' and i['weighting']==method}
            a,b=(np.array([100*float(p[k][label]) for k in ('N1','C1')]) for label in ('ctrl','loss'))
            x=b-a
            for window,edge,agg,terminal in product(('all','Standard','0hr','1hr','3hr','7.5hr'),('mean','left','right'),('available_mean_pct','pooled_pct'),('C1','C1_extra')):
                d={(r['group'],r['feature']):float(r[agg]) for r in ref if r['condition']==window and r['edge']==edge and r['feature'] in ('N1',terminal)}
                # Gad2 overlaps the three subtypes and is a separate contrast.
                P=np.array([[d[k,'N1'],d[k,terminal]] for k in ('Emx','PV','SST','VIP')])
                q=np.array([d['Gad2','N1'],d['Gad2',terminal]])-P[0]
                delta=x[0]/q[0]
                movement=moves(P,x)
                save.append([area,method,window,edge,agg,terminal,fit(P,a),fit(P,b),
                    *[round(v,5) for v in (100*delta,delta*q[1],x[1]-delta*q[1],100*movement)]])
    write_table(out/'move182.tsv','region method condition edge aggregation terminal fit_ctrl_level fit_loss_level Gad2_weight_change_pp C1_pred_pp C1_residual_pp min_transfer_pp',save)
if __name__=='__main__':run(Path(sys.argv[1]))

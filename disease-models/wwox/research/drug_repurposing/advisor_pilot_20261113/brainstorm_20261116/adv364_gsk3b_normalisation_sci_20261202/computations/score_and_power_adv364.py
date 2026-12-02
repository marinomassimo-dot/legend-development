#!/usr/bin/env python3
"""ADV-364: (1) re-derive the report's final scores from its printed formula and printed inputs;
(2) re-simulate the report's stated seizure-count power design (negative binomial, Wald test on log-rate);
(3) show the by-construction property of a ceiling mechanism against a band.
Inputs are typed from the report (rows: composite, P(in band), beta-catenin fold, printed score). No external data.
"""
import json, sys
import numpy as np

rows = [  # rank, name, composite, p_in_band, bcat_fold, printed_score
 (1,"AAV9-WWOX",4.40,0.900,1.00,4.44),(2,"Cannabidiol",3.95,0.644,1.04,3.66),(3,"Tideglusib",3.55,0.745,1.31,3.62),
 (4,"L803-mt",2.77,0.773,1.22,3.21),(5,"Li+adjunct",3.01,0.496,1.48,2.80),(6,"Lithium",2.99,0.496,1.48,2.79),
 (7,"TDZD-8",2.14,0.745,1.31,2.78),(8,"Indirubin/BIO-ac",2.66,0.524,1.75,2.53),(9,"AR-A014418",2.45,0.524,1.75,2.41),
 (10,"TCS2002",2.44,0.524,1.75,2.40),(11,"GSK3b/HDAC6 dual",2.20,0.524,1.75,2.26),(12,"6-BIO",2.17,0.524,1.75,2.25),
 (13,"SB-216763",2.02,0.524,1.75,2.16),(14,"Valproate",3.04,0.163,1.02,2.15),(15,"Metformin",2.46,0.163,1.02,1.80),
 (16,"Elraglusib",2.30,0.325,2.25,1.77),(17,"LY2090314",1.69,0.179,3.65,0.89),(18,"CHIR99021",1.66,0.179,3.65,0.88)]
out = {"score_rederivation": []}
maxdiff = 0
for r,n,c,p,b,s in rows:
    pen = min(1,max(0,(b-1.5)/(3.5-1.5)))
    mine = (0.60*c + 0.40*5*p)*(1-0.35*pen)
    d = round(mine-s,3); maxdiff=max(maxdiff,abs(d))
    out["score_rederivation"].append((r,n,round(mine,3),s,d))
out["max_abs_diff_score"]=maxdiff
# sensitivity: remove the Wnt penalty term and the P(in band) term separately; Spearman vs printed rank
def rank(vals):
    order=sorted(range(len(vals)),key=lambda i:-vals[i]); rk=[0]*len(vals)
    for k,i in enumerate(order): rk[i]=k+1
    return rk
def spearman(a,b):
    ra,rb=rank(a),rank(b); n=len(a); d2=sum((x-y)**2 for x,y in zip(ra,rb)); return 1-6*d2/(n*(n*n-1))
comp=[r[2] for r in rows]; pb=[r[3] for r in rows]; sc=[r[5] for r in rows]
nopen=[0.6*r[2]+2*r[3] for r in rows]
out["spearman_printed_score_vs_composite_only"]=round(spearman(sc,comp),3)
out["spearman_printed_vs_no_wnt_penalty"]=round(spearman(sc,nopen),3)
# Does the Wnt penalty ever reorder the top 15 (beta-cat <= 1.75)? penalty max for 1.75 row is 0.125*0.35
out["wnt_penalty_active_rows"]=[(r[1],round(0.35*min(1,max(0,(r[4]-1.5)/2)),3)) for r in rows if r[4]>1.5]
# (3) by-construction: a mechanism whose fractional-inhibition ceiling f lands activity at 1.6*(1-f) with log-normal variability
rng=np.random.default_rng(364)
def pin(f_ceiling,cv=0.3,lo=0.8,hi=1.2,base=1.6,n=200000):
    # exposure variability scales achieved fraction of the ceiling (saturating): f = ceiling * u/(1+u), u lognormal
    u=np.exp(rng.normal(0,cv*3,n)); f=f_ceiling*u/(1+u)*2  # factor 2 so that median u=1 gives f=ceiling
    act=base*(1-np.clip(f,0,1)); return float(np.mean((act>=lo)&(act<=hi))), float(np.mean(act<lo))
out["by_construction_pin_band"]={str(fc):pin(fc) for fc in (0.2,0.3,0.4,0.5,0.6,0.8,0.95)}
# sensitivity of "P(undershoot)" to the unmeasured lower edge for a potent mechanism (ceiling 0.95) and a ceilinged one (0.4)
out["lower_edge_sweep_potent_ceiling0.95"]={str(lo):pin(0.95,lo=lo)[1] for lo in (0.05,0.2,0.4,0.6,0.8)}
out["lower_edge_sweep_ceiling0.40"]={str(lo):pin(0.40,lo=lo)[1] for lo in (0.05,0.2,0.4,0.6,0.8)}
# (2) power simulation: negative binomial, mean mu0 per animal over 14 d, dispersion k (size), Wald test on log rate (NB GLM)
import math
def nb_wald_power(n,rr,mu0=10.0,k=1.5,reps=4000,seed=1):
    rg=np.random.default_rng(seed); rej=0
    for _ in range(reps):
        y0=rg.negative_binomial(k, k/(k+mu0), n); y1=rg.negative_binomial(k, k/(k+mu0*rr), n)
        # NB2 with common dispersion: estimate k by method of moments on pooled, then Wald on log mean ratio with delta-method SE
        m0,m1=y0.mean(),y1.mean()
        if m0==0 or m1==0: continue
        v0,v1=y0.var(ddof=1),y1.var(ddof=1)
        # variance of log mean = Var(y)/(n*mean^2)
        se=math.sqrt(v0/(n*m0*m0)+v1/(n*m1*m1))
        z=(math.log(m1)-math.log(m0))/se
        if abs(z)>1.96: rej+=1
    return rej/reps
out["power_two_arm"]={}
for rr in (0.30,0.40,0.55,0.70):
    out["power_two_arm"][str(rr)]={str(n):round(nb_wald_power(n,rr),3) for n in (8,10,12,20,30)}
# five-arm inverted-U quadratic test is not re-simulated (report's contrast and test not fully specified)
# (4) the same design with a lower and a higher baseline, to show dependence on the assumed mean (not a WWOX measurement)
out["power_rr0.40_by_assumed_mean"]={str(m):{str(n):round(nb_wald_power(n,0.40,mu0=m,reps=3000),3) for n in (8,12,20)} for m in (3,10,30)}
json.dump(out,open(sys.argv[1] if len(sys.argv)>1 else "score_and_power_adv364_output.json","w"),indent=1)
print(json.dumps(out,indent=1))

"""Dimensional transfer check. Never fit these examples to WWOX RNA."""
import itertools as it,csv,math
def table(fn,heads,rows):
 with open(fn+'.tsv','w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(heads.split())
  for r in rows:w.writerow([round(x,9) if isinstance(x,float) else x for x in r])
# Literature input in rat α-chloralose brain, separately measured, PMC1513183
# Results Fig.4 GSH and PMC2359810 Table 2 Pi → ATP unidirectional flux.
# +/- one reported spread is an arithmetic sensitivity, not a confidence interval.
rows=[]
for v,atp,f,k in it.product([.04,.06,.08],[8.5,9.7,10.9],[.1,.5,1.],[1,10,100]):
 saved=v*k*f/60
 rows.append([v,atp,f,k,saved,100*saved/atp,.01*atp/(v*f/60)])
table('energy','GSH_umol_g_h Pi_ATP_umol_g_min direct_fraction GSH_rate_x spared_umol_g_min pct_of_Pi_ATP multiplier_for_one_pct',rows)
# Per delivered Cys equivalent that ends in GSH, final product is formed
# once. f bypasses GCL, b uses both ligases after ordinary cleavage,
# c uses both after cyclotransfer plus OPLAH. Output matched.
rows=[]
for i in range(11):
 for j in range(11-i):
    f=i/10;c=j/10;b=(10-i-j)/10
    cost=f+2*b+3*c
    assert math.isclose(cost,2-f+c)
    rows.append([f,b,c,cost,2-cost,100*(2-cost)/2])
table('routes','intact_GSS ordinary_cleavage cyclotransfer_and_recovery ATP_per_new_GSH ATP_spared_vs_two percent_spared_on_synthesis_only',rows)
g=.8
rows=[]
for t,d,v in it.product([10,60,300,900,3600],[.001,.01,.05,.10],[.04,.06,.08]):
 volume=v*t/3600
 rows.append([t,d,v,volume/g*100,d*g/volume,1-math.exp(-t/(13*3600))])
table('time','seconds deficit_fraction turnover_umol_g_h gross_synthesis_pct_of_pool multiple_of_turnover_to_replace_deficit fraction_deficit_closed_if_13h_first_order',rows)
# Mixing caveat for two equally represented precursor pairing classes.
# y = f + (1-f) p, where p is the fraction retaining pairing upon
# cleavage and reassembly. Derive a range across mixing assumptions.
table('labels','original_pair_fraction reassembled_pair_chance implied_intact_fraction',
 [[y,p,(y-p)/(1-p) if y>=p else None] for y,p in it.product([.5,.6,.75,.9],[.5,.6,.75,.9])])

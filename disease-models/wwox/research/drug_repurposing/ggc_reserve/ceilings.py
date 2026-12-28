"""Bounds under explicit assumptions. None of the kinetic examples is an estimated WWOX flux."""
import math,csv,itertools
def table(fn,heads,rows):
 with open(fn+'.tsv','w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(heads.split())
  for r in rows:w.writerow([round(x,7) if isinstance(x,float) else x for x in r])
# No unit conversions between cells, tissues and recombinant enzymes.
# Nat Commun doi:10.1038/ncomms1722 Supplementary p4 S1, S2. Ratio of group means.
groups=[('HEK_control',.32,23.5,None),('HEK_siGSS',.37,13.3,None),('HEK_siGSS_mitoGCL',.41,13.9,None),
        ('mouse_brain',.26,24.2,1.46),('mouse_liver',.41,63.9,10.63),('mouse_kidney',1.66,20.7,1.14)]
table('thiols','group reduced_GC_nmol_mg GSH_nmol_mg dimer_pmol_mg GC_to_GSH_pct only_GC_one_pass_H2O2_nmol_mg GSH_one_pass_H2O2_nmol_mg',
      [[name,a,b,d,100*a/b,a/2,b/2] for name,a,b,d in groups])
# Simple saturating response. v/v_ref = r*f(t*x)/f(x), f(x)=x^n/(1+x^n).
# x = reference free reduced gamma-GC relative to its half-saturating concentration.
# t = FINAL accessible substrate divided by reference. r is effective capacity at that workload.
# No assumption about baseline substrate or active enzyme in WWOX. Illustrations only.
rgrid=(.1,.2,1/3,.5,.75,1)
func=lambda x,n: x**n/(1+x**n)
c=[]
for n,x,r,target in itertools.product([.69,1],[.05,.1,.25,.5,1,2],rgrid,[.5,.75,1]):
 a=func(x,n)
 u=target*a/r
 possible=u<1
 t=(u/(1-u))**(1/n)/x if possible else None
 if possible:assert abs(r*func(t*x,n)/a-target)<1e-8
 c.append([n,x,r,target,a,r/a,r*func(2*x,n)/a,int(possible),t])
table('capacity','hill reference_over_half effective_capacity desired_fraction baseline_fraction ceiling two_x_ref attainable_at_finite_substrate final_vs_reference',c)
# Fitted nowhere. A saturable loss process alternative. At steady state P=s/k.
# A fractional drain q of that starting pool recovers in 1-exp(-k*t) in a first-order refill model.
# k and s expressed relative to untreated reference. Time = one reference half-life.
rows=[]
for s,k in [(1,1),(.5,.5),(.5,.25),(.5,1),(.25,.5)]:
 rows.append([s,k,s/k,1-2**(-k),1/k])
table('turnover','relative_production relative_loss_constant relative_resting_amount restored_fraction_at_ref_half_time relative_half_time',rows)
# One active-site reducing event uses two reduced equivalents as two thiols per peroxide.
# For ONE OFF amount, no replenishment beyond the indicated fractional recycling.
# e.g. if 2 reduced substrate units available at start of n pulses and a fraction h of
# consumed pairs returns per recovery interval, a repeated equal peroxide load L satisfies
# L*(1+(n-1)*(1-h))<=1. Sustained GSR consumes one NADPH per recovered pair.
table('repeat','pulses fraction_of_consumed_pair_restored upper_fixed_load_per_pulse_from_one_pair restored_pairs_before_last',
 [[k,h,1/(1+(k-1)*(1-h)),(k-1)*h/(1+(k-1)*(1-h))] for k,h in itertools.product([1,2,4,8],[0,.25,.5,.75,.9,1])])
# Steady carrier abundance proportional to synthesis * half-life. RNA-to-protein factor is unknown.
with open('carriers.tsv') as f:
 r=[v for v in csv.DictReader(f,delimiter='\t') if v['gene']=='SLC25A39']
table('offset','model RNA translation_times_half_life_for_equal_protein lower_omit upper_omit',
 [[v['sample'],float(v['ratio']),1/float(v['ratio']),1/float(v['omit_high']),1/float(v['omit_low'])] for v in r])

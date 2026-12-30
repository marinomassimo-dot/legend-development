"""Recompute descriptive checks for n3. Only public, rounded group summaries.
Run with python3 -B transfer.py. No simulation or patient data.
"""
from math import comb, expm1, sqrt

def conditional_excess(mu, days=3):
    """Fixed-rate Poisson over days, retaining baseline with at least two events."""
    return mu*mu/(days*(expm1(mu)-mu))

def paired(baseline, treated, t_ratio):
    halfwidth=(baseline-treated)/t_ratio*2.570582  # 0.975 quantile for five df
    print('daily decline percent, paired 95% limits for absolute difference')
    print(100*(1-treated/baseline),baseline-treated-halfwidth,baseline-treated+halfwidth)

def main():
    paired(13.9,4,1.731)
    print('selected contribution to the 19-mouse mean, sign tail under exchangeability')
    print(13.9*6/19,2/2**6)
    print('selection alone with stationary Poisson, analytical daily upper bound',2/3)
    print('conditional daily excess for 0.1, 1, 4 and 13.9 expected daily events')
    print([conditional_excess(3*x) for x in (.1,1,4,13.9)])
    # Fig. 6 of the OV350 work, if rounded 62% = 8/13
    print('Fisher two-sided tail implied by 8/13 vs 0/15, fixed margins')
    terms=[comb(13,k)*comb(15,8-k) for k in range(9)]
    print(sum(a for a in terms if a<=terms[-1])/sum(terms))
    print('zero events in fifteen, two-sided exact 95% upper limit',1-.025**(1/15))
    print('hypothetical free fraction at nominal EC50 if total concentrations in nM were comparable')
    print(261.4/4200,261.4/372)
if __name__=='__main__':main()

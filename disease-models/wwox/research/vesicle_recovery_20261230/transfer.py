"""Sensitivity of substrate arguments. No individual data. Published aggregate means only."""
from math import sqrt
import csv
with open('transfer.tsv','w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['source','metric','value','definition'])
    def add(source,k,r,s):w.writerow([source,k,round(r,6),s])
    # Liang. Ratios in the minimal stimulation subset. Mean of products need not equal product of means.
    for a,o,q,t in [('control',1.39,1.17,1.69),('MeAIB',1.30,0.55,0.64)]:
        add('16914680 Fig7',a+'_product',o*q,'post/pre occurrence times potency from separate means')
        add('16914680 Fig7',a+'_observed',t,'post/pre mean response including failures')
        add('16914680 Fig7',a+'_difference',t-o*q,'rounding, averaging or dependence unresolved')
    # Supplementation in rats. Exploratory check without repeated-measures model.
    x,sx,y,sy=5.21,1.56,2.50,.92
    assert abs(x+2.29-7.5)<.001 and abs(y+2.58-5.08)<.001
    for k,r,s in [('plasma',630.1/562.9,'ratio of plasma concentrations'),
            ('convulsive',x/y,'early mean daily convulsive frequency ratio'),
            ('absolute',x-y,'early difference in mean convulsive seizures per day'),
            ('marginal_se',sqrt(sx**2+sy**2),'assuming independent arms with reported SEM'),
            ('standardized',(x-y)/sqrt(sx**2+sy**2),'difference in marginal SE units, not Fisher LSD'),
            ('ratio_treated',x/7.5,'ratio of mean convulsive to mean total daily rates'),
            ('ratio_control',y/5.08,'ratio of mean convulsive to mean total daily rates')]:
        add('31900092 Figs1-2',k,r,s)
    # Arbitrary dimensionless states, normalized to baseline, not estimates of these experiments.
    for name,F,G,I,A in [('delivery',1,.8,.8,1),('receiver',1,1,.8,1),('compensated',1.25,1,1,1.125)]:
        for unit,quantity in [('fusion',F),('GABA',G),('effect',I)]:add('counterfactual',name+'_'+unit,A/quantity,'hypothetical cost per '+unit)

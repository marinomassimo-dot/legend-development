"""Cross-preparation timing thought experiment. Do not fit a WWOX rate."""
import math,csv
with open('kinetics.tsv','w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['frequency_Hz','first_reported_divergence_s','hypothetical_tau_s','fraction_of_empty_to_full'])
    for hz,t in [(10,.8),(20,.2),(30,.3)]:
        for tau in [4,20,40]:
            w.writerow([hz,t,tau,round(-math.expm1(-t/tau),6)])

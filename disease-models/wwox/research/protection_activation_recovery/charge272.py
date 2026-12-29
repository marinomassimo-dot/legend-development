"""Passive countermodel from Breton et al., Table 1 and S4, PMID 34634460.
Run python3 charge272.py > charge272.tsv. Current in pA, voltage in mV,
time in ms, resistance in megohms. Group means are not paired recordings.
"""
from math import expm1
# threshold, resistance, resting potential, time constant, cells, animals
groups = {
    'pyr_WT': (-43.77,102.88,-79.25,18.55,13,5),
    'pyr_HT': (-40.30,143.26,-75.51,18.79,15,6),
    'pyr_KO': (-41.32,143.03,-73.62,21.25,40,15),
    'in_ctl': (-40.40,149.97,-67.11,10.58,5,4),
    'in_KO': (-42.97,118.32,-71.52,10.03,6,5),
}
def charge(threshold, resistance, resting, tau, duration):
    return 1000*(threshold-resting)/(resistance*(-expm1(-duration/tau)))
def report():
    print('context\tms\tcells\tanimals\tgap_mV\tpassive_pA\tgap_vs_own_control_pA')
    for cell in ('pyr','in'):
        keys=[k for k in groups if k.startswith(cell)]
        ref=groups[keys[0]]
        for duration in (1,5,20,100,500):
            base=charge(*ref[:4],duration)
            for k in keys:
                t,r,v,tau,n,a=groups[k]
                value=charge(t,r,v,tau,duration)
                print(k,duration,n,a,round(t-v,2),round(value,3),round(value-base,3),sep='\t')
            # One-factor substitutions into control with KO mean of one field.
            for j,name in enumerate(('threshold','R','rest','tau')):
                fields=list(ref[:4])
                fields[j]=groups[keys[-1]][j]
                value=charge(*fields,duration)
                print(cell+'_only_'+name,duration,'NA','NA',round(fields[0]-fields[2],2),
                      round(value,3),round(value-base,3),sep='\t')
if __name__ == '__main__':
    report()

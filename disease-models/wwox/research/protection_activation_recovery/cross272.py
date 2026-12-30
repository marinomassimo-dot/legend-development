"""Identify the input duration at which two group-mean passive proxies cross.
Perturbations use single printed ± terms only as a stress test. No distributional claim.
Run python3 cross272.py > cross272.tsv.
"""
from charge272 import charge, groups
errors = {'HT':(1.40,15.49,1.81,0.77),'KO':(1.09,8.88,1.36,1.53)}
def crossing(models):
    def contrast(x):
        return charge(*models['KO'],x)-charge(*models['HT'],x)
    low,high=1.,500.
    first,last=contrast(low),contrast(high)
    # Ratio of the two exponential charging factors is monotone for distinct taus.
    if first*last>0:
        edge='none'
    else:
        for i in range(60):
            mid=(low+high)*.5
            if contrast(mid)*first>0: low=mid
            else: high=mid
        edge=round((low+high)*.5,4)
    return (round(first,4),round(last,4),edge)
def report():
    models={k:list(groups['pyr_'+k][:4]) for k in errors}
    print('perturbation\tKO_HT_1ms_pA\tKO_HT_500ms_pA\tcross_ms',end='\n')
    print('means',*crossing(models),sep='\t')
    for key in errors:
        for j,term in enumerate(('Vm_threshold','R','Vm_rest','tau')):
            for sign in (-1,1):
                alt={k:list(m) for k,m in models.items()}
                alt[key][j]+=sign*errors[key][j]
                print(key+'_'+term+('_down' if sign<0 else '_up'),*crossing(alt),sep='\t')
if __name__=='__main__':report()

"""Illustrative equilibrium endpoint, dimensionless. No claim about time constants."""
from ordinals import save
def evaluate(x,m,h):
    return 1/(1+(x/m)**h)
a=[]
for tag,m,h in [('reference',1,1.1),('shift',1.8,1.5)]:
    for base in [0,.25,.5,1,2,4]:
        for evoked in [.25,.5,1]:
            before=evaluate(base,m,h);after=evaluate(base+evoked,m,h)
            a.append([tag,base,evoked,before,after,before-after,after/before])
save('tonic.tsv','curve background pulse first next difference ratio',a)

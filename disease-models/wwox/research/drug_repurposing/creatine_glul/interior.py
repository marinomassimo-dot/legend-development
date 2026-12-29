"""Post hoc interior challenge to the binary grid. Quasi-random points are not a prior."""
from buffer import *
from scipy.stats import qmc
def run():
 keys=['respiration','coupling','sodium','malic','dic','exchange','nitrogen','transfer']
 points=qmc.Sobol(d=len(keys)+3,scramble=True,seed=20261229).random_base2(10)
 with (P/'interior.tsv').open('w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow(['mpc',*keys,'snat','shunt','pre_existing','base','added','flat','variable_base','variable_added'])
    for tag in ('intact','mpc_low'):
        for x in points:
            pars={k:AXES[k][0]+(AXES[k][1]-AXES[k][0])*v for k,v in zip(keys,x)}
            c=replace(CASES[tag],**pars,snat=int(x[-3]>.5),shunt=int(x[-2]>.5))
            args=setup(c)
            vals=[work(args),work(args,1),work(args,0,'flat')]
            b=args[5]
            b[-12]=b[-6]=(0,x[-1])
            vals.extend([work(args),work(args,1)])
            w.writerow([tag,*np.round(list(pars.values()),8),c.snat,c.shunt,round(x[-1],8),*np.round(vals,7)])
if __name__=='__main__':run()

"""Illustrative kinetic envelope. No biochemical parameter estimated in WWOX. Ratios are inputs, not rates."""
from tools_vt import *
import math
def main():
 t=load('glial_scope.tsv','gate gene')
 x=load('leverage.tsv','sample gate floor_or_bins match gene label')
 sets={}
 for site in ('state','no_reactivity','reactive','with_Ttr','two_families','deep'):
    sets['glia_'+site]=[float(t[site,g]['agg_ratio']) for g in ['Gclc','Gclm']]
 for site in ('exc','PV'):
    for readout in ['aggregate_cpm','mean_cpm']:
        def r(g):
            def val(group):
                h=('P17',site,'500','depth',g,group) if site=='exc' else ('P37_42',site,'5','depth',g,group)
                return float(x[h][readout])
            return val('KO')/val('control') if site=='exc' else val('Wwox')/(.5*(val('NT')+val('ST')))
        sets[site+'_'+readout]=[r(g)for g in ['Gclc','Gclm']]
 out=[];cross=[]
 for k,(rnaC,rnaM) in sets.items():
    for alpha,beta in [(1,1),(.5,.5),(0,1),(1,0),(0,0)]:
        c=rnaC**alpha;m=rnaM**beta
        # Sensitivity to ATP, normalized to hypothetical holo Km. Cys, glutamate, GSH held nonlimiting or identical.
        for a in [.1,1,6,60,1e6]:
            eff=4.4*(6+a)/(1+a)
            threshold=(c-1)/((eff-1)*(1-m)) if m!=1 else None
            if threshold!=None and not (0<threshold<1 and threshold*m<=c):threshold=None
            cross.append([k,alpha,beta,a,c,m,eff,threshold])
            for h in [1/8,1/7,.25,.5,.75,1]:
                holo=min(c,h*m)
                # Independent dimensioned rates normalized to one initial catalytic subunit times free catalytic turnover.
                def rate(C,H,x):return 4.4*H*x/(1+x)+(C-H)*x/(6+x)
                flux=rate(c,holo,a)/rate(1,h,a)
                assert abs(flux-(c+(eff-1)*holo)/(1+(eff-1)*h))<1e-10
                if alpha==beta==0:assert abs(flux-1)<1e-10
                out.append([k,alpha,beta,a,c,m,h,holo,flux,1/flux,rate(c,holo,a/2)/rate(1,h,a)])
 write('gcl_kinetic','gate alpha beta ATP_K C M h holo_loss equal_ATP threshold_other_factors half_ATP',out)
 write('gcl_crossover','gate alpha beta ATP_K C M relative_holo boundary',cross)
if __name__=='__main__':main()

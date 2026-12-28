"""Algebraic dependence in change vs baseline. Aggregate hypothetical sensitivity only."""
import math,sys,csv
from pathlib import Path

def run(out):
    x,y=1.61,1.93
    sx,sy=.28,.31
    r=-math.sqrt(.21)
    # Under Y=X+change and identical observations across summaries.
    sd=-sx*r+math.sqrt((sx*r)**2+sy**2-sx**2)
    error=-r*sx*sd
    latent=sx*sx-error
    assert 0<latent<min(sx*sx,sy*sy)
    assert abs(-error/(sx*math.sqrt(error+sy**2-latent))-r)<1.e-10
    rows=[
        ['absolute_GSH_fold',y/x],['tCr_fold',7.06/6.49],
        ['ratio_of_means_fold',(y/7.06)/(x/6.49)],
        ['assumed_correlation',r],['implied_change_SD',sd],
        ['shared_SD',math.sqrt(latent)],['unshared_pre_SD',math.sqrt(error)],
        ['unshared_post_SD',math.sqrt(sy*sy-latent)],
        ['unshared_pre_CV',math.sqrt(error)/x],
        ['eight_percent_only_r',-(.08*x)**2/(sx*sd)]]
    with (out/'baseline154.tsv').open('w',newline='') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['sensitivity','value'])
        writer.writerows([[k,round(v,6)] for k,v in rows])

if __name__=='__main__':
    run(Path(sys.argv[1]))

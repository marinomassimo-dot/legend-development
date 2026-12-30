"""Adversarial multiplicative changes needed to erase point-estimate direction.
A per-library bound f allows x/f to x*f. Ratios of independently affected components allow f squared.
"""
from region import np,csv,Path,tab,sys
def main(out):
    by={(r['model'],r['gene'],r['reference']):np.array([np.nan if r[k]=='NA' else float(r[k]) for k in ['C1','C2','K1','K2','K3','K4']]) for r in csv.DictReader((out/'expanded.tsv').open(),delimiter='\t')}
    rows=[]
    for g,d in [('long','CPM'),('SLC4A8','CPM'),('SLC4A10','SLC4A8'),('SLC4A10','long'),('short','CPM'),('SLC38A1','CPM'),('SLC38A2','CPM'),('SLC38A1','SLC38A2')]:
        x=by['ext_short',g,d]
        y=by['ext_compete',g,d]
        if np.any(x<=0) or np.any(y<=0):continue
        obs=np.isfinite(y)
        r=np.where(obs,y/x,np.nan)
        powers=1 if d=='CPM' else 2
        w0=np.array([-.5]*2+[.25]*4)
        direction=np.sign(w0 @ np.log(x))
        for omit in range(-1,6):
            w=w0.copy()
            if omit>=0:w[omit]=0
            w[w<0]/=-w[w<0].sum()
            w[w>0]/=w[w>0].sum()
            assert np.isclose(abs(w).sum(),2) and np.isclose(w.sum(),0)
            full=w @ np.log(x)
            cur=w @ np.log(np.where(obs,y,x))
            rem=abs(w[~obs]).sum()
            needed=np.exp(max(0,direction*cur)/(rem*powers)) if rem else np.nan
            worst=np.exp(max(0,direction*full)/2)
            rows.append([g,d,['none','C1','C2','K1','K2','K3','K4'][omit+1],np.exp(full),worst,worst**(1/powers),*r,rem,needed])
    tab(out/'reference_bounds.tsv','gene ref omit short_panel_fold factor component_factor C1 C2 K1 K2 K3 K4 unknown_weight remaining_component_factor',rows)
if __name__=='__main__':main(Path(sys.argv[1]))

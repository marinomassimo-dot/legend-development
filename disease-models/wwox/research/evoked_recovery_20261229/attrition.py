"""Descriptive tipping values under missing controls only. All ratios positive, equally weighted on logs."""
from region import np,csv,Path,sys,tab
def run(out):
    rows=[]
    for r in csv.DictReader((out/'quant_contrasts.tsv').open(),delimiter='\t'):
        if r['metric']!='cpm' or r['reference'] not in ['SLC4A8','ADK','MPC1','HCN2']:continue
        vs=np.array([float(r[k]) for k in ['C1','C2','K1','K2','K3','K4']])
        if min(vs)<=0:raise ValueError(r)
        a,b=np.exp([np.log(t).mean() for t in (vs[:2],vs[2:])])
        for p in (1,2):
            m=b*(b/a)**(2/p)
            assert np.isclose((a*a*m**p)**(1/(2+p)),b)
            rows.append([r['setting'],r['type'],r['numerator'],r['reference'],a,b,b/a,p,m,m/a,m/min(vs),m/max(vs)])
    tab(out/'attrition.tsv','setting type numerator reference observed_WT observed_KO fold missing tipping tipping_WT tipping_min tipping_max',rows)
if __name__=='__main__':run(Path(sys.argv[1]))

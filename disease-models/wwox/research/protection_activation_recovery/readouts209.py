"""Descriptive audit of source columns. No reconstructed sample identities.
python3 readouts209.py CACHE OUTPUT
"""
from reader198 import tables
from general194 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def run(folder,out):
    r=dict(tables(folder,'208.sha256'))
    pairs=[];avail=[];tails=[];envelope=[]
    for L,f,start in [('U2F','Fig.5',3),('U1M','Fig. S5',4)]:
        def col(c):
            return {i:v[c] for i,v in r[f].items() if i>=start and c in v}
        def vec(c):return np.array(list(col(c).values()))
        a=vec('B').mean()
        nc=vec('L')
        for s,q,h,t in zip('BCD','GHI','LMN',['NC','G1','G2']):
            u,v,z=vec(s),vec(q),vec(h)
            common=set(col(s))&set(col(q))
            g=np.array([col(s)[i]for i in common]);b=np.array([col(q)[i]for i in common])
            factor=(b@g)/(b@b)
            pairs.append([L,t,len(u),len(v),a,len(common),factor,abs(g-a*b).max(),sum(abs(g-a*b)<.01),sum(abs(g-factor*b)<.01),len(set(u.astype(int))&set(np.round(v*a).astype(int))),np.corrcoef(g,b)[0,1]])
            size=len(v)
            avail.append([L,t,len(z),size,len(z)/size,np.sum(z>1),z.mean(),np.quantile(z,.5),z.max()])
            for frac in [0,.05,.1,.2]:
                sel=lambda w:np.sort(w)[int(len(w)*frac):len(w)-int(len(w)*frac)]
                kept=sel(z);other=sel(nc)
                tails.append([L,t,frac,len(kept),kept.mean(),kept.mean()/other.mean(),np.median(kept)/np.median(other),kept.max()])
            if L=='U1M':
                assert size==56 and len(u)==56
                for a0 in [0,1,nc.max()]:
                    minmean=z.sum()/56
                    maxmean=(z.sum()+(56-len(z))*nc.max())/56
                    meancontrol=(nc.sum()+(56-len(nc))*a0)/56
                    need=(56*meancontrol-z.sum())/(56-len(z))
                    envelope.append([L,t,len(z),56-len(z),a0,meancontrol,minmean,maxmean,need,need/z.max()])
    save(out,'redundancy','line arm spike_entries frequency_entries nc_scale common_rows best_scalar max_diff_vs_nc below_001_vs_nc below_001_vs_fit unique_shared_counts pearson_in_sheet_order',pairs)
    save(out,'coverage','line arm index_entries rate_entries fraction above_one mean median max',avail)
    save(out,'tail','line arm trim_each_tail n mean ratio medianratio max',tails)
    save(out,'envelope','line arm observed missing scenario_missing_NC NC_mean KD_min KD_max missing_average_for_equality ratio_to_max_observed_arm',envelope)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))

"""Public tissue transfer. Run transfer312.py OUT with the 308 inputs."""
from receptor308 import readtissue,counts,REGIONS,np,sys,dump,Path
GENES='NPTN BSG EMB SLC16A7 SLC16A1 ATP2B1 ATP2B2 ATP2B3 ATP2B4 GABRG2 SLC12A5 GAD2 SLC32A1 GABRD GABRA1'.split()
def panels():
    for name,method,data,c,mat in readtissue(GENES+['SV2A','SYT1']):
        yield name,method,c,np.zeros(len(c)),data
    seq,t=counts()
    for r in REGIONS:
        take=np.array([i.startswith(r+'_')for i in seq])
        use=np.array(seq)[take]
        c=np.array(['P47T/P47T'not in s for s in use])
        sex=np.array(['_M'in s for s in use])
        yield 'GSE215425',r,c,sex,{g:t[g][take]for g in GENES+['SV2A','SYT1']}

def tissue(out):
    a=[]
    for study,method,ctrl,sex,values in panels():
        refs={g:values[g]for g in ['BSG','NPTN','GABRG2','EMB','GABRA1']}
        refs['syn']=np.sqrt(values['SV2A']*values['SYT1'])
        for g in GENES:
            for name,r in refs.items():
                if g==name:continue
                x=values[g]
                def one(keep):
                    if (r[keep]<=0).any()or(x[keep]<=0).any():return np.nan
                    shifts=[]
                    for z in np.unique(sex):
                        p=keep&(sex==z)
                        if not(p&ctrl).any()or not(p&~ctrl).any():return np.nan
                        def v(s):return np.log(x[s]/r[s]).mean()
                        shifts.append(v(p&~ctrl)-v(p&ctrl))
                    return np.exp(np.mean(shifts))
                base=one(np.ones(len(x),bool))
                oth=[one(t)for t in ~np.eye(len(x),dtype=bool)]
                ok=[i for i in oth if np.isfinite(i)]
                a.append([study,method,g,name,sum(ctrl),sum(~ctrl),sum(x==0),sum(r==0),base,len(ok),min(ok,default=np.nan),max(ok,default=np.nan)])
    dump(out/'transfer312.tsv','study method target denominator control loss target_zero ref_zero relative valid_omissions low high',a)
if __name__=='__main__':tissue(Path(sys.argv[1]))

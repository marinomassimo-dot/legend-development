"""Run from repo root with pinned bulk public RNA files.
python3 capacity226.py OUT
"""
import junction215 as j
from junction215 import *
from profiles177 import reference,CELL
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
panel=('Pnpo Pdxk Pdxp Prosc Plpbp Alpl Aldh7a1 Rfk Flad1 Slc52a2 Slc52a3 '
       'Slc25a32 Gad1 Gad2 Slc32a1 Syt1 Syn1 Snap25 Map2 Pvalb Sst Slc6a1 '
       'Gls Slc38a1 Abat Aldh5a1 Glul Slc6a11 Srr Got2 Gpt2 Gpt Sdha Sdhb Cs Dld Ogdh Mpc1 Mpc2 '
       'Aldh1l1 Aqp4 Sox9 Hepacam Dlx1 Dlx2 Lhx6 Erbb4 Wwox').upper().split()
pan={'SYN':'SYT1 SYN1 SNAP25 MAP2','AS':'ALDH1L1 AQP4 SOX9 HEPACAM','INH':'SLC32A1 GAD1 GAD2','SUB':'DLX1 LHX6 ERBB4','MIT':'SDHA SDHB CS OGDH'}
def ratios(out):
    j.genes=panel;results=[];support=[];per=[]
    for model,layer,x,c,allrows,q,k in j.datasets():
        if model=='GSE156243':
            available=counts()[1]
            j.genes=[g for g in panel if g in available]
        n=len(c)
        M=np.log2(allrows[(allrows>0).all(1)])
        center=np.median(M-M.mean(1,keepdims=True),0)
        obs={g:np.log2(v)-center for g,v in x.items()if np.min(v)>0}
        for z,group in pan.items():
            if all(g in obs for g in group.split()):obs[z]=np.mean([obs[g]for g in group.split()],0)
        for g,v in x.items():
            support.append([model,layer,g,len(v),sum(v>0),min(v),max(v)])
        for g,v in obs.items():
            per.extend([[model,layer,g,i,'ctrl'if c[i] else 'mut',z]for i,z in enumerate(v)])
        for g,v in obs.items():
            for h,y in [('scale',np.zeros(n)),*((h,v)for h,v in obs.items()if h in ['GAD1','GAD2','SLC32A1','SYN','AS','MIT','INH','PDXK','RFK','ALDH5A1','ABAT','PDXP','PNPO','GLUL','GOT2','SUB']and h!=g)]:
                d=v-y
                def fold(keep):return 2**(d[keep&~c].mean()-d[keep&c].mean())
                om=[fold(np.arange(n)!=i)for i in range(n)]
                results.append([model,layer,g,h,fold(np.arange(n)>=0),min(om),max(om),2**(q[k]@d)if q is not None else np.nan])
    save(out,'quantity','study layer gene ref fold low high sexbalanced',results)
    save(out,'coverage','study layer gene n positive smallest largest',support)
    save(out,'centered','study layer gene column group log2',per)
def origin(out):
    names,x=reference()
    save(out,'origin','gene '+' '.join(CELL)+' largest',[[g,*a,CELL[np.argmax(a)]]for g in panel if g in names for a in [x[names.index(g)].mean(1)]])
    with open(out/'profiles223.tsv')as f: old=list(csv.DictReader(f,delimiter='\t'))
    new=[]
    for a,m in product(['VISp','ALM'],['donors','cells','reads']):
        q={r['subclass']:{k.upper():v for k,v in r.items()} for r in old if r['area']==a and r['mode']==m}
        for g in panel:
            t=['Pvalb','Sst','Vip','Other','EX']
            if g in q['EX']:
                z=np.array([float(q[k][g])for k in t])
                new.append([a,m,g,*z,z[0]/z[1]if z[1]>0 else np.nan])
    save(out,'subclass','area method gene PV SST VIP Other EX PV_over_SST',new)
if __name__=='__main__':
    out=Path(sys.argv[1])
    ratios(out);origin(out)

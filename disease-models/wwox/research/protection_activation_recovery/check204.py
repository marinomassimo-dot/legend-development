"""Audit instability of long-read assignments. Never equate a gene column to a certain identity."""
from mix204 import *
from extract195 import model
def review(d,out):
    check(d,'long195.sha256');check(d,'model195.sha256')
    with (out/'tx204.tsv').open()as f:
        names={r['stable']:r['gene']for r in csv.DictReader(f,delimiter='\t')}
    m,keys,mat=loadmatrix(d,set(names))
    info,_=model(d,set(names))
    calls=[];obs=[];rat=[]
    for k,i in zip(keys,mat):
        expected=names[k[0]]
        calls.append([expected,k[0],k[1],int(k[1].startswith(expected+'-')),int(k in info),int(info.get(k,['',False])[1]),i.sum()])
    save(out,'tags','expected stable label same_prefix annotated coding support',calls)
    for mode in ('gene_id','prefix','annotated','coding'):
        dat={g:np.zeros(len(m))for g in names.values()}
        for k,r,i in zip(keys,calls,mat):
            h={'gene_id':1,'prefix':r[3],'annotated':r[4],'coding':r[5]}[mode]
            if h:dat[r[0]]+=i
        for reg,typ in product(['VisCortex','Hippocampus'],['All','ExciteNeuron','InhibNeuron','Astro','Oligo']):
            sel=(m[:,2]==reg)&((m[:,4]==typ)if typ!='All'else True)
            for a,b in [('Pcca','Pccb'),('Mccc1','Mccc2'),('Slc5a6','Hlcs')]:
                values=[]
                for age in ('P14','P21','P28','P56'):
                    take=sel&(m[:,0]==age)
                    val=[]
                    for spec in sorted(set(m[take,1]))+['Total']:
                        u=take&(m[:,1]==spec)if spec!='Total' else take
                        x=dat[a][u].sum();y=dat[b][u].sum()
                        f=x/y if y else np.nan
                        obs.append([mode,reg,typ,a,b,age,spec,x,y,f])
                        val.append(f)
                    values.append(np.array(val))
                r,e=values[:2]
                if len(r)!=3 or len(e)!=3 or min(r)<=0:continue
                with np.errstate(divide='ignore',invalid='ignore'):
                    z=e[:2,None]/r[None,:2]
                    rat.append([mode,reg,typ,a,b,e[2]/r[2],z.min(),z.max()])
    save(out,'bylabel','method region type left right age replicate a b ratio',obs)
    save(out,'agefold','method region type left right P21_over_P14 min_pair max_pair',rat)
if __name__=='__main__':review(Path(sys.argv[1]),Path(sys.argv[2]))

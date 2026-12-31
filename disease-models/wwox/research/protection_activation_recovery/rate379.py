"""Public Kv3 A421V workbook, within-column comparison across rate and pulse position. CACHE OUT."""
from synapse375 import verified,parse,re,np,sys,Path,dump
def run(cache,out):
    f=verified(cache,'raw.xlsx','9e0ed68fe28062b4a443445cd17805f8ef481ab0dc8a6bc555a0626b5c90fe7d')
    ans=[];key=[]
    for j in range(11,15):
        r=parse(f,j)
        age='P16-21' if j<13 else 'P32-42'
        group='WT'if j%2 else 'A421V'
        date=2 if j==11 else 3
        cols=[k[:-1]for k in r if re.fullmatch('(?:[D-Z]|[A-Z]{2})'+str(date),k)]
        dates=np.array([r[i+str(date)]for i in cols])
        waves={}
        for hz in (20,40,80,120):
            start,=[int(k[1:]) for k,v in r.items()if k.startswith('B')and k[1:].isdigit()and v==str(hz)+' Hz'and 15<int(k[1:])<80]
            size=hz//4
            assert np.array_equal([r.get('C'+str(start+i)) for i in range(size)],np.arange(1,size+1))
            amp=lambda val:-val if isinstance(val,float)else np.nan
            q=np.array([[amp(r.get(c+str(t))) for t in range(start,start+size)]for c in cols])
            waves[hz]=q
        x=waves[20]
        for hz,y in list(waves.items())[1:]:
            k=hz//5
            assert k/(hz)==4/20
            ends=np.isfinite(x[:,[0,4]]).all(1)&np.isfinite(y[:,[0,4,k]]).all(1)
            full=np.isfinite(x).all(1)&np.isfinite(y).all(1)
            key.append([j,age,group,hz,len(cols),np.isfinite(x[:,0]).sum(),np.isfinite(y[:,0]).sum(),ends.sum(),full.sum()])
            for subset,sel in [('endpoints',ends),('complete',full)]:
                a=x[sel];b=y[sel];d=dates[sel]
                if not len(d):continue
                assert (a[:,0]>0).all() and (b[:,0]>0).all()
                values={'first':(a[:,0],b[:,0]),'pulse5':(a[:,4],b[:,4]),'time200':(a[:,4],b[:,k]),'relative5':(a[:,4]/a[:,0],b[:,4]/b[:,0]),'relative200':(a[:,4]/a[:,0],b[:,k]/b[:,0])}
                if subset=='complete':
                    values.update(sum_peaks=(a.sum(1),b.sum(1)),average=(a.mean(1),b.mean(1)),first5=(a[:,:5].sum(1),b[:,:5].sum(1)))
                for name,(u,v)in values.items():
                    delta=v-u
                    unique=np.unique(d)
                    drop=[delta[d!=p].mean()for p in unique] if len(unique)>1 else [np.nan]
                    ans.append([j,age,group,hz,subset,name,len(u),len(unique),u.mean(),v.mean(),delta.mean(),np.median(delta),int(sum(delta>0)),min(drop),max(drop)])
    dump(out/'scope379.tsv','sheet age group Hz columns first20 firstFast shared full',key)
    dump(out/'rate379.tsv','sheet age group Hz subset endpoint pairs dates avg20 avgFast change median positive omit_date_min omit_date_max',ans)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))

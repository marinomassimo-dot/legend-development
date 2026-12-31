"""Public Allen r2.1 synchronous trains, same exact driver. Cache with events280 and small, OUT."""
from same390 import *
from trains281 import keep
def trains(t,hz,gap):
    hit=keep(t,hz,gap,last=12)
    for arr in (t['onset'],t['time']):
        hit&=(abs(1000*np.diff(arr[:,8:12],axis=1)-1000/hz)<=2.00001).all(1)
    return {tuple(row.astype(int)):i for i,row in zip(np.flatnonzero(hit),t['stim'][hit,:12])}
def test(q,out):
    groups=rows(q);ans=[];parts=[]
    for rule in ['clean','qc','all']:
        for hz,gaps in [(10,[250]),(20,[250]),(50,[125,250,500,1000,4000]),(100,[250])]:
            for gap in gaps:
                arr={};slices=set();n=0;count=0;lat=[];volt=[];noise=[]
                for src,targets in groups.items():
                    def valid(a):
                        if rule=='clean' and (a['has_electrical']or a['has_polysynapse']):return False
                        return rule=='all'or a['qc_pass']
                    e,p=[[z for z in targets if z[1]==tag and valid(z[0])]for tag in ['E','PV']]
                    if not e or not p:continue
                    da=[];dl=[];dv=[];dn=[];cnt=0
                    for (aa,_,first),(bb,_,second) in product(e,p):
                        a=trains(first,hz,gap);b=trains(second,hz,gap)
                        common=sorted(set(a)&set(b))
                        if not common:continue
                        hit=[[k[h]for h in common]for k in (a,b)]
                        assert np.allclose(first['time'][hit[0],:12],second['time'][hit[1],:12])
                        def mean(key,scale):
                            vs=[z[key][idx,:12] for z,idx in zip((first,second),hit)]
                            return np.stack([np.array([v[:,0].mean(),v[:,5:8].mean(),v[:,8].mean(),v[:,9:12].mean()])*scale for v in vs])
                        da.append(mean('mv',1))
                        dn.append(mean('noise',-1e3))
                        dv.append(mean('v',1e3))
                        dl.append([1e3*(z['synlat']or np.nan)for z in (aa,bb)])
                        n+=1;cnt+=len(common);count+=len(common)
                        slices.add(aa['slice_id'])
                    if da:
                        arr[src]=np.mean(da,0);lat.append(np.mean(dl,0));volt.append(np.mean(dv,0));noise.append(np.mean(dn,0))
                        parts.append([rule,hz,gap,len(da),cnt,*arr[src].ravel()])
                if arr:
                    vals=np.stack(list(arr.values()))
                    before=vals[:,:,0]
                    for name,v in [('mV',vals),('sham',np.array(noise)),('holding',np.array(volt))]:
                        for j,what in enumerate(['first','late','restart','followers']):
                            d=v[:,1,j]-v[:,0,j]
                            ans.append([rule,hz,gap,name,what,len(slices),len(vals),n,count,*v[:,:,j].mean(0),d.mean(),sum(d>0),np.median(d),sum((before>0).all(1)),*(np.mean(lat,0))])
                else:ans.append([rule,hz,gap,'mV','all',0,0,0,0,*[np.nan]*8])
    dump(out/'shared390.tsv','rule hz gap signal endpoint slices drivers contrasts common_trains E PV difference PV_gt_E median_diff both_first_positive E_onset_ms PV_onset_ms',ans)
    dump(out/'parts390.tsv','rule hz gap contrasts common_trains E_first E_late E_restart E_follow PV_first PV_late PV_restart PV_follow',parts)
if __name__=='__main__':test(*map(Path,sys.argv[1:]))

"""Known positive additions in real traces, no synthetic observations treated as biology.
Paired before and after score changes per placement. Detecting a pre-existing peak is no gain.
"""
from detect import *
from waves import dt
def calibrate(meta,a,b,td,rise,fall,width,full):
 s,p,sd=estimate(a,b,td)
 region=16. # left margin for scoring
 frames=round(region/dt)
 # choose 41 placements per 60 ms from 10 to 50 ms, excluding outside data
 mids=[-70.,420.,500.]
 t=np.arange(-frames,frames+1)*dt
 template=pulse(t,rise,fall)
 for key,start in zip(['pre','gap','far'],mids):
    anchors=seg(start,start+41)
    z=np.lib.stride_tricks.sliding_window_view(a,2*frames+1,axis=-1)[:,:,anchors.start-frames:anchors.stop-frames:5,:].copy()
    assert z.shape==(len(a),4,41,161)
    x=z.reshape(-1,len(t))
    # local window has origin −16 rather than −100
    def hits(q):
        v=score(q,td)
        cut=slice(frames-round(width/dt),frames+1+round(width/dt))
        u=calls(v)[:,cut].max(axis=1)
        return u.reshape(z.shape[:-1]) > sd[None,:,None]*4
    h=hits(x)
    for mag in ([1,2,3,5,8,12,20,30] if full else [3,8,20]):
        added=hits(x+mag*template)
        for j,label in enumerate(names[:4]):
            left=h[:,j,:];right=added[:,j,:]
            yield dict(**meta,template=td,rise=rise,decay=fall,width=width,window=key,route=label,mag=mag,placements=left.size,already=int(left.sum()),detected=int(right.sum()),new=int((~left&right).sum()),lost=int((left&~right).sum()))
def run(folder,which):
 res=[]
 for meta,a,b in recordings():
    if which=='pilot' and meta['pair']!=114916:continue
    for template,rise,decay,width in [(10,.55,10,1.6),(10,1.5,20,1.6),(10,.25,5,1.6),(5,.55,10,1.6),(20,.55,10,1.6),(10,.55,10,.8)]:
        res.extend(calibrate(meta,a,b,template,rise,decay,width,template==10 and rise==.55 and width==1.6))
 dump(folder/(which+'_recovery.tsv'),res)
if __name__=='__main__':run(Path(sys.argv[1]),sys.argv[2])

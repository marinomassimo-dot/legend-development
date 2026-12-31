"""Audit pulse flags and inhibitory response eligibility. One record per preparation per hold."""
from detect import *
from slots import dump
def align(r):
    path=root/'detail'/(r['ext_id']+'.json')
    a=json.loads(path.read_text())
    out={}
    for q in a:
        assert q['status']=='pass' and q['hz_known']==0
        key=q['sweep'],q['driver']
        assert key not in out
        out[key]=q
    for m,x,y in paired(r):
        two=[out[m['sweep'],k] for k in ('A','B')]
        assert all(w['hold']==m['hold'] for w in two)
        yield m,two,x,y
def subsets(r):
    which=list(align(r))
    clips={h:[p for p in which if p[0]['hold']==h] for h in [-55,-70]}
    main=int(r['independent'] and min(map(len,clips.values()))>=3)
    for h,v in clips.items():
        if not v:continue
        m,q,x,y=zip(*v)
        single=np.array([[r['ns']==[1]*9 for r in ps] for ps in q])
        valid=np.array([[all(x[2]==x[3]==1 for x in r['verification']) for r in ps] for ps in q])
        pulse=np.array([[r['ns']for r in ps]for ps in q])
        flags=np.array([[[x[2:] for x in r['verification']]for r in ps]for ps in q])
        assert flags.shape==(len(v),2,9,2) and set(flags.ravel())<={0,1}
        latency=np.array([[r['ms']for r in ps]for ps in q],dtype=float)
        ok=single.all(axis=1)
        quality=valid.all(axis=1)
        key=dict(pair=r['pair_id'],hold=h,primary=main,n=len(m),A_leads=sum(t['order'] for t in m))
        yield key,pulse,flags,latency,ok,quality,q,np.array(x),np.array(y)
def run(out):
    data=[];dur=[];sweep=[];multi=[];availability=[]
    for j,r in selected():
        post=[np.load(root/'crossed'/(r['ext_id']+'.'+str(r[k])+'.npz'))['meta']for k in ('postid','post2')]
        a,b=post
        c=len(a);assert len(b)==c
        assert np.array_equal(a[:,[0,1]],b[:,[0,1]])
        same_post=(a[:,10]==b[:,10])&(a[:,10]!=0)
        cond=same_post&(np.abs(a[:,9]-a[:,10])<=5)
        assert np.array_equal(a[:,9],b[:,9],equal_nan=True)
        availability.append(dict(index=j,pair=r['pair_id'],routes=c,known=int(((a[:,10]!=0)&(b[:,10]!=0)).sum()),matched_hold=int(same_post.sum()),with_driver=int(cond.sum()),quartets=len(list(paired(r)))))
        for key,pulse,flags,l,ok,quality,q,x,y in subsets(r):
            sweep.append(dict(**key,single=int(ok.sum()),qc=int(quality.sum()),both=int((ok&quality).sum())))
            for d,tag in enumerate(['A','B']):
                u=pulse[:,d];g=flags[:,d]
                t=l[:,d][(u==1).all(axis=1)]
                stats={f'lag_{k}':round(float(np.median(t[:,k-1])),6) if len(t)else 'NA' for k in [1,8,9]}
                data.append(dict(**key,driver=tag,total=u.size,zero=int((u==0).sum()),one=int((u==1).sum()),multiple=int((u>1).sum()),xc=int(g[:,:,0].sum()),yc=int(g[:,:,1].sum()),single=len(t),**stats))
                for row in q:
                    for tags,width,xc,yc in row[d]['verification']:
                        if len(tags)>1:multi.append([key['pair'],key['hold'],tag,width,tags[0],tags[1],xc,yc])
                        dur.append((key['hold'],width,len(tags),xc,yc))
    dump(out/'coverage.tsv',availability);dump(out/'signals.tsv',data);dump(out/'single.tsv',sweep)
    tab=Counter(dur)
    dump(out/'signal_qc.tsv',[dict(hold=h,duration_ms=w,tags=t,X=xc,Y=yc,count=c)for (h,w,t,xc,yc),c in sorted(tab.items())])
    groups={}
    for v,h,tag,w,b,e,xc,yc in multi:groups.setdefault((v,h,tag,w),[]).append([b,e,xc,yc])
    dump(out/'double.tsv',[dict(pair=v,hold=h,driver=tag,width=w,n=len(a),first_ms=round(np.median(np.array(a)[:,0]),6),second_ms=round(np.median(np.array(a)[:,1]),6),qc_x=int(np.array(a)[:,2].sum()),qc_y=int(np.array(a)[:,3].sum()))for (v,h,tag,w),a in groups.items()])
if __name__=='__main__':run(Path(sys.argv[1]))

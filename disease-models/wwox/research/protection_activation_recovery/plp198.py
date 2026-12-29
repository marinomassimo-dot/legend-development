"""Paired questions, two distinct optic nerve studies. Public supplemental data only.
python3 plp198.py CACHE OUTPUT
"""
from dissociate198 import *
def download(d):
    url='https://journals.plos.org/plosbiology/article/file?type=supplementary&id=10.1371/journal.pbio.3000943.s001'
    p=d/'pbio3000943.s001.xlsx'
    if not p.exists():
        r=requests.get(url,timeout=22)
        r.raise_for_status()
        assert r.content[:2]==b'PK'
        p.write_bytes(r.content)
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='84bda2615ead7d7a20f9d52db86645bdd0091cc3446af8d7c00cd5d7e9151ed5'
def getp(data,n,k):
    return np.array([r[k]for i,r in sorted(data['Fig_'+n].items())if i>=5 and isinstance(r.get(k),float)])
def curves(data,n):
    r=data['Fig_'+n]
    ix=[i for i,x in sorted(r.items()) if i>=6 and isinstance(x.get('A'),float)and isinstance(x.get('B'),float)]
    t=np.array([r[i]['A']for i in ix]);assert np.all(np.diff(t)>0)
    for code,group in enumerate(('control','null')):
        first=[k for k in r[4]if k>='F'][code]
        last=r[4].get('L') and 'L' or 'K'
        cols=[k for k in r[5]if k>=first and (code==1 or k<last)]
        y=np.array([[r[i].get(c)if isinstance(r[i].get(c),float)else np.nan for i in ix]for c in cols])
        tab=np.array([r[i]['BD'[code]]for i in ix])
        err=np.nanmax(abs(y.mean(0)-tab))
        for a in y:
            ok=np.isfinite(a)
            if not ok.all():a[~ok]=np.interp(t[~ok],t[ok],a[ok])
        yield group,t,y,err,len(cols)
def compare(d,out):
    download(d)
    data=dict(tables(d,'plp198.sha256'))
    pairs=[];audit=[];dt=[];across=[];by=[]
    for n in ('2A','2D','3B','3D','4B','4C','4D','4F','4G','4H','5D','5F'):
        r=data['Fig_'+n]
        for c1,c2 in zip('BDFHJLNPR' if n[0]=='3' else 'B','CEGIKMOQS'):
            a=getp(data,n,c1);b=getp(data,n,c2)
            assert len(a)>1 and len(b)>1
            q=interval(a,b)
            label=str(r[3].get(c1,n)).replace('\n',' ').strip()
            pairs.append([n,label,len(a),len(b),a.mean(),b.mean(),b.mean()-a.mean(),min(q),max(q),*extreme(a,b)])
    for n in ('3A','3C','4A','4E'):
        for code,(g,t,y,err,m)in enumerate(curves(data,n)):
            comp={'3A':'3B','3C':'3D','4A':'4D','4E':'4H'}[n]
            audit.append([n,g,len(t),m,comp,len(getp(data,comp,'BC'[code])),err,t[0],t[-1]])
            if n[0]!='4':continue
            # First crossing sustained for at least 60 seconds. Origin at scheduled reperfusion.
            grid=np.arange(0,29.501,.05)
            val=np.array([np.interp(grid+30,t,v)for v in y])
            for label,table in [('all',val)]+[('omit'+str(j),np.delete(val,j,axis=0))for j in range(len(val))]:
                z=table.mean(0)
                for scale in ['baseline','plateau']:
                    p=z if scale=='baseline'else (z-z[0])/(z[grid>=25].mean()-z[0])
                    for frac in [0.2,0.3,0.4,0.5,0.6,0.7,0.8]:
                        time=next((grid[j]for j in range(len(grid)-20) if np.min(p[j:j+21])>=frac),np.nan)
                        dt.append([n,g,label,scale,frac,time])
                for a,b in [(0,5),(5,15),(15,25),(25,29.5)]:
                    k=(grid>=a)&(grid<=b)
                    by.append([n,g,label,a,b,np.trapezoid(z[k],grid[k])/(b-a)])
    for n in ('4A','4E'):
        for g in ['control','null']:
            for scale in ['baseline','plateau']:
                for frac in [0.2,0.3,0.4,0.5,0.6,0.7,0.8]:
                    a=[r[-1]for r in dt if r[0]==n and r[1]==g and r[3]==scale and r[4]==frac]
                    e=np.array(a[1:])
                    across.append([n,g,scale,frac,a[0],sum(np.isfinite(e)),len(e),np.min(e),np.max(e)])
    save(out,'plp','panel level n_control n_null mean_control mean_null difference pair_min pair_max extreme labels',pairs)
    save(out,'trace','panel group time_points trajectories quant_panel summary_n max_mean_error start end',audit)
    save(out,'cross','panel group scale fraction minutes_to_sustained omit_reached omissions earliest latest',across)
    save(out,'area','panel group omit first last average',by)
if __name__=='__main__':compare(*map(Path,sys.argv[1:]))

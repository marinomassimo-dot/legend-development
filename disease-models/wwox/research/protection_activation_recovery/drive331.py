"""Public mouse population summaries only. Run drive331.py CACHE OUT."""
import csv,hashlib,io,sys,urllib.request,zipfile
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path.cwd()/'framework/scripts'))
from loop4_checks import baseline
url='https://raw.githubusercontent.com/elifesciences-publications/code-Sanzeni-inhibition-stabilization-cortex/2ca4a875bfb814bea36ccaa46257f59494fa1f6e/data.zip'
def data(cache):
    f=cache/'Sanzeni.zip'
    if not f.exists():
        f.write_bytes(urllib.request.urlopen(url,timeout=60).read())
    b=f.read_bytes()
    assert hashlib.sha256(b).hexdigest()=='8c09990411d3476e95602635613a456244877f6cf69037d7b13b6720ca56f2ea'
    with zipfile.ZipFile(io.BytesIO(b))as z:
        d={}
        for name in ('dynamics_I','dynamics_E','PVChronos_data','PVReacher_data','V1_data','V1_data_befor_anest','V1_data_after_anest','S1_data','M1M2_data'):
            with np.load(io.BytesIO(z.read('data/'+name+'.npz')),allow_pickle=False)as v:d[name]={k:v[k]for k in v.files}
    return d
def pop(d,c):
    v=d['dynamics_'+c]
    t=np.rint((v['t']-.020)*1000).astype(int)
    a=v['rate']
    assert np.array_equal(t,np.arange(-319,480))and np.isfinite(a).all()
    assert len(set(zip(*(v[k]for k in('mouse','rec_day','channel','unit')))))==len(a)
    return t,a,v['mouse']
def dump(path,keys,rows):
    with open(path,'w')as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(keys.split())
        for row in rows:w.writerow([format(x,'.8g')if isinstance(x,(float,np.floating))else x for x in row])
def run(cache,out):
    d=data(cache);r=[];support=[]
    for name,n,k in [('PVChronos_data',42,22),('PVReacher_data',27,24)]:
        v=d[name];mask=v['isInhibitory']==1
        baseline('negatives',sum(v['initialSlope'][mask]<0),k,axes=[('units',sum(mask))],reference_axes=[('units',n)],settings=name,reference_settings=name,atol=0)
    mice=np.intersect1d(d['dynamics_I']['mouse'],d['dynamics_E']['mouse'])
    assert len(mice)==4
    def make(c,w,b,s,e):
        t,a,m=pop(d,c)
        assert np.array_equal(np.unique(m),mice)
        baseline('units',len(a),56 if c=='I'else 111,axes=[('bins',len(t))],reference_axes=[('bins',799)],settings=c,reference_settings=c,atol=0)
        mean=lambda l,h:a[:,(t>=l)&(t<=h)].mean(1)
        early=mean(1,w)-mean(-b,-1);late=mean(s,e)-mean(-(e-s+1),-1)
        sub=lambda x:np.array([np.mean(x[m==j]) for j in mice])
        x,y=sub(early),sub(late)
        r.append([c,w,b,s,e,len(a),sum(early>0),sum(late<0),sum((early>0)&(late<0)),early.mean(),late.mean(),len(mice),
                 sum(x>0),sum(y<0),x.mean(),y.mean(),x.min(),x.max(),y.min(),y.max()])
        return x,y
    for w in [8,12,16,24]:
        for b in [w,100,250]:
            for s,e in [(25,100),(50,300),(200,450)]:
                x,y=make('I',w,b,s,e)
                z,k=make('E',w,b,s,e)
                support.append([w,b,s,e,len(mice),sum((y<0)&(k<0)),sum((x>0)&(y<0)&(k<0)),sum((x>0)&(z<0)),np.min([(x.sum()-u)/3 for u in x]),np.max([(x.sum()-u)/3 for u in x])])
    keys=[tuple(v[:4])for v in support]
    assert len(keys)==len(set(keys))==36
    dump(out/'drive331.tsv','class width base late_start late_end units early_up late_down early_up_late_down mean_early mean_late mice mice_early_up mice_late_down balanced_early balanced_late min_early max_early min_late max_late',r)
    dump(out/'joint331.tsv','width base late_start late_end mice both_late_down plus_early_I_up early_I_up_E_down early_I_drop_low early_I_drop_high',support)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))

"""Independent assessment in mouse visual GABA Patch-seq from Gouwens et al.
python3 independent266.py VIS_CACHE OUT after visual266.py. See independent266.md.
"""
from visual266 import *
from grid266 import runmodels,dummies
from interaction249 import dump
keys='Kcnq5 Kcnq2 Kcnq3 Kcna1 Hcn1 Hcn2 Kcnj11 Abcc8 Gpx1 Gsr Gclc Gclm Gss'.split()

def prep(q,m,rs,cat):
    path=matrix(q,m,cat)
    cache=q/('wide_'+cat+'.npz')
    ids=[r['transcriptomics_sample_id']for r,x in rs]
    if not cache.is_file():
        counts=[];names=[]
        with path.open()as f:
            a=next(csv.reader(f))[1:]
            assert len(a)==len(set(a))
            select=np.array([a.index(id)for id in ids])
            for line in f:
                k,text=line.split(',',1)
                v=np.fromstring(text,sep=',',dtype=np.int64)
                assert len(v)==len(a) and v.min()>=0
                counts.append(v[select]);names.append(k.strip('"'))
        assert all(names.count(g)==1 for g in keys)
        np.savez_compressed(cache,names=names,ids=ids,counts=np.array(counts,dtype=np.int64).T)
    y=np.load(cache)
    assert ids==list(y['ids'])
    x=y['counts'];cols=[list(y['names']).index(t)for t in keys]
    assert (x.sum(1)>0).all()
    return x[:,cols],x.sum(1),(x>0).sum(1)
def nearest(points,target,span=40):
    s=sorted((amp,v)for amp,v in points.items()if v is not None)
    if not s or target<s[0][0] or target>s[-1][0]:return np.nan
    a=max(p for p,v in s if p<=target);b=min(p for p,v in s if p>=target)
    if b-a>span:return np.nan
    return np.interp(target,[a,b],np.log([points[a],points[b]]))
def measure(rows,k='base',dur=1000,take='first',program='all'):
    if not rows:return None
    d={}
    for t in (rows if take=='first'else rows[::-1]):
        if not t['stable']:continue
        if program=='coarse'and 'COARSE'not in t['label']:continue
        if program=='final'and 'MICRO'in t['label']:continue
        d.setdefault(t['pA'],t)
    neg=[(t['end']-t['v'])*1000/u for u,t in d.items()if -110<=u<=-30 and t[k][0]==0]
    if not neg:return None
    r=float(np.median(neg))
    if not 0<r<1000:return None
    tt={amp:(z[k][1] if z[k][0]and 0<z[k][1]<dur else None)for amp,z in d.items()if amp>0}
    pos=sorted(u for u,t in tt.items()if t is not None)
    if not pos:return None
    lo=pos[0];info=d[lo];below=[u for u in tt if u<lo]
    res={'new':int(info['label'].startswith('X')),'bracket':int(bool(below)),'v':info['v'],'r':r,'threshold':lo,'gap':lo-max(below,default=0),'grid':float(lo%20),'rel125':nearest(tt,1.25*lo)}
    for step in (0,20,40,80,100):
        i=lo+step;t=tt.get(i)
        res['lag'+str(step)]=np.log(t) if t else np.nan
        if i not in d:continue
        trial=d[i]
        res['pre'+str(step)]=trial['v'];res['seq'+str(step)]=trial['sweep']-info['sweep']
        res['n'+str(step)]=trial[k][2]
        res['fail'+str(step)]=float(not t)
        res['capped'+str(step)]=np.log(t if t else dur)
        res['first'+str(step)]=trial[k][3]
        res['last'+str(step)]=trial[k][4]
        res['order'+str(step)]=float(trial['sweep']<info['sweep'])
        res['noisy'+str(step)]=float(trial['pre_sd']>.5 or abs(trial['hold'])>100)
    return res
def assemble(q,m,selected_rows):
    ex,depth,ng=prep(q,m,selected_rows,'exon')
    it,deep,ig=prep(q,m,selected_rows,'intron')
    norm=lambda z,t:np.log1p(1e6*z/t[:,None])
    exo=norm(ex,depth);intr=norm(it,deep);comb=norm(ex+it,deep+depth)
    data=[]
    for i,(r,x)in enumerate(selected_rows):
        assert len(r['T-type Label'])>2
        f=q/'audited'/(r['cell_specimen_id']+'.json')
        y=json.loads(f.read_text())
        assert y['digest']==x['sha256_checksum']
        region,layer=re.match('([A-Za-z]+)(.*)',r['structure']).groups()
        age=float(r['age'][1:]) if r['age'].startswith('P') else {'6 wks':42}[r['age']]
        tag=dict(kind=r['T-type Label'],layer=layer,area=region,sex=r['biological_sex'],age=age,
                  batch=r['transcriptomics_batch'],example=int(r['ephys_session_id']=='606098055' or r['cell_specimen_id'] in ('639701690','718049075')),
                  logex=np.log(depth[i]),logng=np.log(ng[i]),logit=np.log(deep[i]),traces=y['rows'])
        tag.update(dict(zip(keys,exo[i])))
        tag.update(panel=exo[i,-5:].mean(),detected=float(exo[i,0]>0),intron=intr[i,0],combined=comb[i,0])
        data.append(tag)
    return data

def evaluate(q,out):
    m=get(q);r=selected(q,m)
    db=assemble(q,m,r)
    modes={'primary':{},'short':{'dur':600},'last':{'take':'last'},'lower':{'k':'low'},
           'coarse':{'program':'coarse'},'final':{'program':'final'}}
    scores=[];coverage=[];runs=[]
    cfg=['Kcnq5','detected','intron','combined','Kcnq2','Kcna1','Gpx1','panel']
    for mode,pars in modes.items():
        subset=[]
        for d in db:
            x=measure(d['traces'],**pars)
            if x:subset.append({**d,**x})
        if not subset:continue
        for label in ('lag0','lag20','lag40','lag80','lag100','rel125','threshold','n20','first20','last20','fail20','capped20'):
            if mode!='primary' and label not in ('lag20','lag0','rel125'):continue
            k=[i for i in subset if np.isfinite(i.get(label,np.nan))]
            if not k:continue
            coverage.append([mode,label,len(db),len(subset),len(k),sum(x['detected']for x in k),
                             sum(x['order20']for x in k if 'order20'in x),sum(x['gap']>40 for x in k),sum(x['bracket']for x in k),sum(x['new']for x in k),
                             np.median([np.exp(x[label])if label.startswith(('lag','rel','capped'))else x[label] for x in k])])
            for spec in (['base','no_exemplar','match','adjust','depth','detected','after','quiet','visp','resistance_free','old','new','layer23','layer5'] if mode=='primary'and label=='lag20' else ['base']):
                cells=[x for x in k if not (spec=='no_exemplar'and x['example']) and
                       not(spec=='match' and x['layer']not in ('2/3','5')) and
                       not(spec=='detected'and not x['detected']) and not(spec=='after' and x['order20']) and
                       not(spec=='quiet'and x['noisy20'])and not(spec=='visp'and x['area']!='VISp') and
                       not(spec=='old'and x['new']) and not(spec=='new'and not x['new']) and
                       not(spec=='layer23'and x['layer']!='2/3')and not(spec=='layer5'and x['layer']!='5')]
                if len(cells)<35:continue
                v=lambda key:np.array([a[key]for a in cells])
                X=np.c_[v('age'),v('v'),v('logex'),v('logng')]
                if spec!='resistance_free':X=np.c_[X,np.log(v('r')),1000/v('r')]
                categorical=['kind','layer']
                if spec in ('adjust','depth'):
                    X=np.c_[X,v('logit'),v('gap'),v('threshold'),v('threshold')**2,v('order20'),v('pre20')]
                    categorical+=['area','sex']
                if spec=='depth':categorical.append('batch')
                C=np.column_stack([dummies(v(k))for k in categorical])
                Z=np.column_stack([v(g)for g in cfg])
                y=v(label)
                a=runmodels(X,C,Z,y,np.arange(len(y)))
                for i,key in enumerate(cfg):
                    if spec=='detected'and key=='detected':continue
                    scores.append([mode,label,spec,key,len(y),*a[i]])
    dump(out/'visual266.tsv','mode target adjustment gene mice slope min_train max_train base_MSE candidate_MSE fractional_MSE_drop improved_mice',scores)
    dump(out/'coverage266.tsv','mode target selected valid available positive before_first broad_grid bracket series_X median_original_units',coverage)
    print('coverage',coverage[:2])
if __name__=='__main__':evaluate(*map(Path,sys.argv[1:]))

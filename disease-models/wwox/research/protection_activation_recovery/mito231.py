"""Cross-model mitochondrial background and PV interaction.
python3 mito231.py MOSAIC_CACHE MITOCARTA_CACHE OUT from the repository root.
Download mouse.mitocarta3.0.html and human.mitocarta3.0.html from
https://personal.broadinstitute.org/scalvo/MitoCarta_Download/ as mouse3.html and human3.html.
"""
from peer230 import panel,counts,tagsets,design,REGIONS,labels,readtissue
from contrast228 import comparable,aggregate,effects
from balance227 import load,support
from junction215 import *
import re,hashlib
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def annotations(cache,out):
    ann=[]
    for line in (out/'231.sha256').read_text().splitlines():
        sha,name=line.split()
        b=(cache/name).read_bytes()
        assert hashlib.sha256(b).hexdigest()==sha
        rows=[re.findall(r'<td[^>]*>(.*?)</td>',r.replace('&nbsp',' '))for r in b.decode(errors='replace').splitlines()if r.startswith('<tr><td>')]
        assert len(rows)==(1140 if 'mouse' in name else 1136)
        ann.append({r[0].upper():(r[5],r[6])for r in rows})
    return {k:[a[k]for a in ann]for k in set(ann[0])&set(ann[1])}
def tissue(cache,out):
    ann=annotations(cache,out)
    cols,allx=counts()
    tags,cb=tagsets(cols)
    core={};rows=[];reg=[]
    for r in REGIONS:
        jj=design(cols,cb if r=='CB'else tags,[r])[0]
        u={g:v[jj]for g,v in allx.items()}
        core[r]=panel(u,~labels([cols[j]for j in jj])[0],np.stack(list(u.values())))
    for study,layer,x,c,total in readtissue(list(allx)):
        core[study+'.'+layer]=panel(x,c,total)
    for layer in ['coding','all']:
        s='.'+layer
        studies=['GSE158681'+s,'GSE158682'+s,'CTX','GSE156243.gene','PFC','HPC','GSE158681-nestin'+s,'GSE158681-null'+s,'CB']
        for k in [4,8,9]:
            ds=[core[m]for m in studies[:k]]
            g=sorted(set(ann).intersection(*(set(d)for d in ds)))
            for key,sel in [('common',g),('matrix',[h for h in g if all(x[0]=='Matrix'for x in ann[h])]),('amino',[h for h in g if all('Amino acid metabolism'in x[1]for x in ann[h])]),('FeS',[h for h in g if all('Fe-S-containing'in x[1]for x in ann[h])])]:
                mat=np.array([[d[name]for d in ds]for name in sel])
                if 'ABAT'not in sel:continue
                med=np.median(mat,0)
                sign=np.r_[-np.ones(min(k,8)),np.ones(max(0,k-8))]
                x=mat[sel.index('ABAT')]
                z=(mat-x)*sign>=-1e-10
                ok=np.all(z,1)
                below=(mat-np.array([d['GAD2']for d in ds]))*sign>0
                rows.append([layer,k,key,len(sel),sum(np.all(below,1)),sum(ok),sum(np.all((mat-med)*sign>0,1)),int(np.all((x-med)*sign>0)),','.join(np.array(sel)[ok])if sum(ok)<55 else 'many'])
                if k==9:
                    for m,d,mm in zip(studies,ds,med):
                        reg.append([layer,key,m,len(sel),2**mm,*[2**(d[h]-mm)for h in ['ABAT','ALDH5A1','GAD2']]])
    save(out,'matched','layer k set n direction_Gad2 magnitude_ABAT direction_panel ABAT_pass examples',rows)
    save(out,'region','layer set study n median ABAT ALDH5A1 GAD2',reg)
def mosaic(cache,out):
    gs,a,d,x,litter,cat,masks=load(cache,out)
    pick=['ABAT','ALDH5A1','GAD2','GAD1','SLC6A1','SLC32A1','PDXK','PDXP','WWOX','PNPO','SDHA','SDHB','SYT2','SLC38A1']
    names=pick+['ABAT/ALDH5A1','ABAT/GAD2','ABAT/SLC32A1','GAD2/GAD1','SLC6A1/SLC32A1','PDXK/PDXP','ABAT/SDHA','ALDH5A1/SDHA','SDHA/SDHB']
    x=x[:,[gs.index(h)for h in pick]]
    results=[]
    def estimate(v,q):
        t=np.array([aggregate(r,q)for r in v])
        with np.errstate(divide='ignore',invalid='ignore'):
            m=np.stack([t[:,:,pick.index(k)]/t[:,:,pick.index(h)]for k,h in [pair.split('/')for pair in names[len(pick):]]],axis=2)
            return effects(np.concatenate([t,m],axis=2))
    for bins in [5,1,10]:
        groups=[support(masks[k],cat,a,d,bins)for k in ['ctxPV','ctxOtherI']]
        for wt in ['overlap','source']:
            g=comparable(groups,cat,wt)
            sources=set(cat[b[0][0],0]for b,w in g[0])
            lit=set(litter[b[0][0]]for b,w in g[0])
            h=[sum(len(b[0])for b,w in s)for s in g]
            for metric,data in [('CPM',x/d[:,None]),('raw',x),('det',(x>0).astype(float))]:
                z=estimate(g,data)
                hsub=[[[pair for pair in v if litter[pair[0][0][0]]!=l] for v in g]for l in sorted(lit)]
                loo=np.stack([estimate(y,data)[2]for y in hsub])
                for i,comp in enumerate(['0v1','0v2','2v1']):
                    for j,name in enumerate(names):
                        vals=loo[:,i,j]
                        results.append([bins,wt,metric,comp,name,*h,len(sources),len(lit),*z[:,i,j],min(vals),max(vals)])
    save(out,'subtype','bins weights statistic arms gene pv_n rest_n mice litters pv rest relative min_omit max_omit',results)
if __name__=='__main__':
    cache,ann,out=map(Path,sys.argv[1:])
    tissue(ann,out);mosaic(cache,out)

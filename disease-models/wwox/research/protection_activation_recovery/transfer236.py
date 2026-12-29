"""Cross-context transfer from the matched astrocyte study. Reuse contrasts234.tsv.
Run from repository root with python3 transfer236.py OUT"""
from repeated216 import *
from peer230 import panel
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def rank(x):
    d=np.array(x)
    return ((d[:,None]>d[None,:]).sum(1)+.5*(d[:,None]==d[None,:]).sum(1))
def corr(x,y):
    return np.corrcoef(rank(x),rank(y))[0,1] if len(x)>=4 else np.nan
def main(out):
    rows=list(csv.DictReader(open(out/'contrasts234.tsv'),delimiter='\t'))
    sets={k:set(r['gene'].upper()for r in rows if k in r['panel'].split(','))for k in ['ion','redox','selected']}
    ext={key:{r['gene'].upper():float(r[key+'_lfc']) for r in rows if r[key+'_lfc']!='NA' and float(r[key+'_mean'])>=20} for key in ['global','astro','astro_sfn']}
    cols,allx=counts()
    tags,cb=tagsets(cols)
    core={};a=[];b=[];conditions={}
    for r in REGIONS:
        jj=design(cols,cb if r=='CB'else tags,[r])[0]
        u={g:v[jj]for g,v in allx.items()}
        conditions[r]=(u,~labels([cols[j]for j in jj])[0],np.stack(list(u.values())))
        core[r]=panel(*conditions[r])
    for study,layer,x,c,total in readtissue(list(allx)):
        core[study+'.'+layer]=panel(x,c,total)
        conditions[study+'.'+layer]=(x,c,total)
    for name,y in core.items():
        for g in sorted(set.union(*sets.values())):
            a.append([name,g,y.get(g,np.nan),*(e.get(g,np.nan)for e in ext.values())])
        for k,m in sets.items():
            shared=sorted(m.intersection(y,*ext.values()))
            for ref,x in ext.items():
                z=np.array([x[g]for g in shared]);v=np.array([y[g]for g in shared])
                direction=sum(v*z>0)
                c1=corr(z,v)
                hi=(abs(z)>.1)&(abs(v)>.1)
                b.append([name,k,ref,len(z),direction,c1,sum(hi),sum(hi&(v*z>0)),corr(z[hi],v[hi]),sum(z<0),sum(v<0)])
    save(out,'profile','target gene wwox global astro astro_sfn',a)
    save(out,'compare','target set ref n same rho n_over_point1 same_over_point1 rho_over_point1 neg_ref neg_target',b)
    names=['GSE158682.coding','CTX','GSE156243.gene']
    keeplog=sorted(sets['selected'].intersection(*(core[g]for g in names),*ext.values()))
    uq={source:np.array([tab[g]for g in keeplog])for source,tab in [*ext.items(),*((k,core[k])for k in names)]}
    robust=[]
    for source,val in uq.items():
        for ref,xc in uq.items():
            mask=[corr(xc,val)]
            if source in names:
                x,c,tot=conditions[source]
                L=np.array([np.log2(x[g])for g in keeplog])
                for i in range(len(c)):
                    other=np.arange(len(c))!=i
                    mask.append(corr(xc,L[:,~c&other].mean(1)-L[:,c&other].mean(1)))
            robust.append([source,ref,len(val),mask[0],min(mask),max(mask)])
    save(out,'common','target ref n rho min_including_omit max_including_omit',robust)
    for r in b:
        if r[0]in ['GSE158682.coding','CTX','GSE156243.gene']and (r[2]!='astro_sfn' or r[1]=='selected'):print(*r)
if __name__=='__main__':main(Path(sys.argv[1]))

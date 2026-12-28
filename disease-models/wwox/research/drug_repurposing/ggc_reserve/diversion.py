"""Unweighted composition, diagnostic of possible conflation of cell types in a tissue ratio."""
from nuclear_io import arms,save,np,panels
from itertools import combinations
genes='Ggct Oplah Gss Gpx1 Chac2 Gclc Slc38a3 Glul'.split()
alloc=[];over=[]
for arm,(d,m,h) in zip(['C','K'],arms):
 for label,limit,a,e,i,o,b,clean in [('base',500,3,2,2,2,2,False),('loose',500,2,1,1,1,1,False),('strict',1000,4,2,2,2,2,True),('blind',500,3,2,2,2,2,False)]:
    # Exclude Glul from astrocyte gate for the blind sensitivity.
    ast=h['astro']+h['alt']+h['extra']-int(label=='blind')*(m['Glul']>0)
    lineage={'glial_A':ast>=a,'neuronal_E':h['exc']>=e,'neuronal_I':h['inh']>=i,'glial_O':h['other']>=o,
             'vascular':(h['vascular']+h['mural'])>=b,'immune':h['immune']>=b,'plexus':h['plexus']>=b}
    n=np.stack(list(lineage.values())).sum(0)
    good=d>=limit
    masks={name:good&x&(n==1) for name,x in lineage.items()}
    if clean:
        for name in masks:
            if name=='glial_A':
                masks[name]&=(h['exc']+h['inh']+h['other']+h['vascular']+h['immune']==0)&(h['plexus']<2)
            elif name.startswith('neuronal'):
                masks[name]&=(ast<2)&(h['vascular']+h['immune']+h['other']==0)
    k=np.stack(list(masks.values())).sum(0)
    masks.update(mixed=good&(n>0)&(k==0),unassigned=good&(n==0),low=~good)
    assert (np.stack(list(masks.values())).sum(0)==1).all()
    masks['all']=np.ones(len(d),bool)
    for name,q in masks.items():
        total=d[q].sum()
        for g in genes:
            v=m[g][q]
            alloc.append([arm,label,name,q.sum(),int(total),g,int(v.sum()),int((v>0).sum()),round(1e6*v.sum()/total,3) if total else None,round(v.sum()/m[g].sum(),4) if m[g].sum() else None])
        for x,y in combinations(genes[:6],2):
            a1=m[x][q]>0;b1=m[y][q]>0
            over.append([arm,label,name,q.sum(),x,y,a1.sum(),b1.sum(),(a1&b1).sum()])
save('alloc','pool gate class nuclei depth gene umi positive cpm fraction',alloc)
save('co_detect','pool gate class nuclei x y seen_x seen_y seen_both',over)

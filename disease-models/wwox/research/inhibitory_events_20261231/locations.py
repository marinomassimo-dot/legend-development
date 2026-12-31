"""Rerun state and depth support for receptor partners in GSE158684. Two pools only."""
from subfield import *
def main(src,nuc,out):
    tests='GABBR1 GABBR2 ADORA1 KCNJ3 KCNJ6 KCTD8 KCTD12 KCTD16 APP CLSTN1 AJAP1 PIANP GNAO1 RGS4 CACNA1B HCN1'.split()
    controls=['GABBR1:GABBR2','GABBR1:ADORA1','ADORA1:KCNJ6','GABBR2:KCNJ6','GABBR2:KCTD12','GABBR2:KCTD16','GABBR1:APP','KCTD12:KCTD16']
    avoid.update(tests)
    genes,z,g=load(nuc);d,X,h=arrays(genes,z)
    for k in tests+validation:
        X[k]=z[genes.index(k)].toarray().ravel()
    gd,panels,ref=external(src,nuc,genes)
    assert not set(tests).intersection(set.union(*(set(v)for v in gd.values())))
    main=[];joint=[]
    for gate,L in assign(h):
        cats={'Exc':L=='Exc','Inh':L=='Inh','Astro':L=='Astro'}
        if gate=='AB3':
            lab,hits=memberships(genes,z,L,gd,30,1)
            cats.update({u:(lab==u)&(L=='Exc')for u in group+['unassigned']})
        for u,ok in cats.items():
            if ok.sum()<10:continue
            state=code(X['DCX']+X['SOX11'],X['CALB1'])if u!='Astro'else code(X['GFAP'],X['CD44'])
            for tag,count,match in [('depth',5,0),('state',5,state),('fine',10,state)]:
                t,w,v=weights(ok,d,g,count,match)
                if v<5:continue
                meta=dict(gate=gate,cls=u,mode=tag,weight=v)
                arms=[(w>0)&(g==j) for j in (0,1)]
                for k in tests:
                    r=[stats(X[k],d,a,w)for a in arms]
                    main.append(dict(**meta,gene=k,**combine(*r,['hit','positive','cpm'])))
                for pair in controls:
                    x,y=pair.split(':')
                    r=[co(X[x],X[y],a,w,t)for a in arms]
                    joint.append(dict(**meta,pair=pair,**combine(*r,['joint','expected']),delta_extra=r[1]['extra']-r[0]['extra']))
    for label,data in [('pool',main),('pairs',joint),('markers',panels)]:dump(out/('GB_'+label+'.tsv'),[serial(r) for r in data])
if __name__=='__main__':main(*map(Path,sys.argv[1:]))

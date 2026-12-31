"""Inhibitory states defined by marker observations only. Sparse labels need not be cell types."""
from capture import *
from lineage import code
def run(src,out):
    genes,z,g=load(src);d,X,h=arrays(genes,z)
    test='KCNJ3 KCNJ6 KCTD8 KCTD12 KCTD16 GABBR1 GABBR2 ADORA1'.split()
    for k in ('CCK CNR1 SNCG TAC1 SYT2 VIP RELN CALB1 KCNC1 HCN2 HCN3'.split()+test):
        X[k]=z[genes.index(k)].toarray().ravel()
    t=h('Pvalb Tac1 Kcnc1');c=h('Cck Cnr1 Sncg')
    p0=h('Pvalb');c0=h('Cck')
    tests={'Pvalb':p0>0,'Cck':c0>0,'Cck_panel':c>=2,'Pvalb_panel':t>=2,
           'Cck_only':(c>=2)&(t==0),'Pvalb_only':(t>=2)&(c==0),'both':(c>=2)&(t>=2),'Sst':h('Sst')>0}
    flow=[];level=[];joint=[]
    for label in ('AB2','AB3'):
        L=dict(assign(h))[label]
        for tag,V in [('Exc',L=='Exc'),('Inh',L=='Inh')]+[(a,b&(L=='Inh'))for a,b in tests.items()]:
            for typ,q in [('depth',0),('state',code(h('Sox11 Dcx'),X['CALB1'])),('sub',code(p0,c0,h('Sst'),h('Vip'),h('Reln')))]:
                if not V.any():continue
                k,w,n=weights(V,d,g,5,q)
                meta=dict(gate=label,subset=tag,mode=typ,overlap=n)
                flow.append(dict(**meta,ctl=int((V&~g).sum()),ko=int((V&g).sum())))
                if n<2:continue
                arms=[(w>0)&(g==j) for j in (0,1)]
                for u in test:
                    r=[stats(X[u],d,m,w)for m in arms]
                    level.append(dict(**meta,gene=u,**combine(*r,['hit','positive','cpm'])))
                for pair in ['KCNJ3:KCNJ6','KCTD12:KCTD16','GABBR2:KCNJ3','GABBR2:KCNJ6','KCTD16:HCN2','KCTD16:HCN3']:
                    u,v=pair.split(':')
                    r=[co(X[u],X[v],m,w,k)for m in arms]
                    joint.append(dict(**meta,genes=pair,**combine(*r,['joint','expected'])))
    for k,records in [('flow',flow),('level',level),('pair',joint)]:dump(out/('inh_'+k+'.tsv'),[serial(r)for r in records])
if __name__=='__main__':run(*map(Path,sys.argv[1:]))

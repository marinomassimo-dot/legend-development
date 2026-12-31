"""Matched Adk vs Adora1 by overlapping region-like and marker strata. Transcript, not enzyme."""
from subfield import *
def main(src,nuc):
    genes,z,g=load(nuc);d,x,h=arrays(genes,z)
    checks=['ADK','ADORA1']
    assert all(t in avoid for t in checks)
    x['CALB1']=z[genes.index('CALB1')].toarray().ravel()
    gd,panels,ref=external(src,nuc,genes)
    L=dict(assign(h))['AB3']
    states=code(x['DCX']+x['SOX11'],x['CALB1'])
    values=[]
    for n,margin in [(30,1),(15,1),(60,1),(30,2)]:
        lab,hits=memberships(genes,z,L,gd,n,margin)
        for u in group+['unassigned','all']:
            ok=(L=='Exc') & ((lab==u) if u!='all'else True)
            if ok.sum()<10:continue
            for st in [-1,0,1,2,3]:
                if (n,margin)!=(30,1) and st!=-1:continue
                a=ok & ((states==st) if st!=-1 else True)
                if a.sum()<10:continue
                _,w,m=weights(a,d,g,5,states)
                if m<5:continue
                for gene in checks:
                    ct,ko=[stats(x[gene],d,(w>0)&(g==j),w) for j in (0,1)]
                    values.append(serial(dict(top=n,margin=margin,cls=u,state=st,weight=m,gene=gene,**combine(ct,ko,['hit','positive','cpm']))))
    dump(Path('availability_zone.tsv'),values)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))

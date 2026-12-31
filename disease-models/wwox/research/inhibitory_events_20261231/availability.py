"""Supply alternatives to a receptor hypothesis. Same P17 pools. Neither transport direction nor flux is observed."""
from subfield import *
def main(src):
    genes,z,g=load(src);d,x,h=arrays(genes,z)
    checks='ADORA1 SLC29A1 SLC29A2 ADK ADA NT5E ENTPD1 ENTPD2 ALPL'.split()
    assert not set(checks).intersection(' '.join([*A.values(),*B.values()]).upper().split())
    for k in ['CALB1']+checks:x[k]=z[genes.index(k)].toarray().ravel()
    out=[]
    for gate,L in assign(h):
        for u in list(A)+['Mixed','Other','All']:
            ok=L==u if u!='All' else d>0
            if ok.sum()<10:continue
            if u in ['Exc','Inh']:v=code(x['DCX']+x['SOX11'],x['CALB1'])
            elif u=='Astro':v=code(x['GFAP'],x['CD44'])
            else:v=None
            for tag,bins,state in [('depth',5,0),('state',5,v),('fine',10,v)]:
                if state is None:continue
                _,w,m=weights(ok,d,g,bins,state)
                if m<5:continue
                for gene in checks:
                    ct,ko=[stats(x[gene],d,(w>0)&(g==j),w) for j in (0,1)]
                    out.append(serial(dict(gate=gate,cls=u,mode=tag,weight=m,gene=gene,**combine(ct,ko,['hit','positive','cpm']))))
    dump(Path('availability.tsv'),out)
if __name__=='__main__':main(Path(sys.argv[1]))

"""Static geometric covariate. Compare assigned coordinates, no binding or activity model."""
from access import *
def run(d):
    rows=[];coverage=[]
    pts=sphere(65536)
    for code,context in configs.items():
        if context.endswith('V0'):continue
        path=d/(code+'.cif.gz')
        res,ent,atom,idx,num=parse(path,code)
        acc={'6W':'P38606','9B':'P50516','6V':'D4A133','6X':'P31404'}[code[:2]]
        entities={q.split()[0]for q in gzip.open(path,'rt') if ' UNP ' in q and acc in q}
        assert len(entities)==1
        chains=sorted({t[6]for t in atom if t[7]in entities})
        assert len(chains)==3
        p=np.array([t[10:13]for t in atom],float)
        r=np.array([dict(C=1.70,N=1.55,O=1.52,S=1.80)[t[2]]for t in atom])
        for chain in chains:
            same=np.array([t[6]==chain for t in atom])
            aa={int(t[16]):t[5]for t in atom if t[6]==chain and t[3]=='CA'}
            sg={int(t[16]):i for i,t in enumerate(atom) if t[6]==chain and t[3]=='SG' and t[5]=='CYS'}
            for pos in [254,277,532]:
                frag='-'.join(aa.get(j,'?')for j in range(pos-4,pos+5))
                coverage.append([code,context,res,acc,chain,pos,len(aa),min(aa),max(aa),aa.get(pos),frag,int(pos in sg)])
                if pos not in sg:continue
                i=sg[pos]
                delta=p-p[i];ds=np.linalg.norm(delta,axis=1)
                close=np.where(~same,ds,np.inf).argmin()
                for radius in (1.4,2.,3.):
                    a,b=[exposed(k,delta,r,radius,pts) for k in (same,np.ones(len(p),bool))]
                    assert b<=a+1e-8
                    rows.append([code,context,res,acc,chain,pos,radius,a,b,ds[close],atom[close][6],atom[close][16],ds[sg[254]] if 254 in sg else None,ds[sg[532]] if 532 in sg else None])
    write('site_a_coverage','pdb context resolution accession chain residue CA first last annotation fragment modelled',coverage)
    write('site_a_areas','pdb context resolution accession chain residue probe_A isolated_A2 complex_A2 distance_A closest near_position dist254 dist532',rows)
if __name__=='__main__':run(Path(sys.argv[1]))

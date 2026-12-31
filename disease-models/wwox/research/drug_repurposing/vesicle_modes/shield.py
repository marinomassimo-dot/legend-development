"""Coarse side-chain sensitivity in native coordinates. Not molecular dynamics or ligand scoring."""
from access import *
def run(d):
    rows=[];pts=sphere(8192)
    for code,context in configs.items():
        targets=[r for r in tsv('site_a_coverage.tsv')if r['pdb']==code and r['residue']=='277']
        if not targets:continue
        res,ent,atom,idx,num=parse(d/(code+'.cif.gz'),code)
        p0=np.array([t[10:13]for t in atom],float)
        r0=np.array([dict(C=1.70,N=1.55,O=1.52,S=1.80)[t[2]]for t in atom])
        for z in targets:
            chain=z['chain']
            t={v[3]:p0[j]for j,v in enumerate(atom) if v[6]==chain and v[16]=='277'}
            v=t['SG']-t['CB'];axis=t['CB']-t['CA'];axis/=np.linalg.norm(axis)
            sel=np.flatnonzero(np.linalg.norm(p0-t['CB'],axis=1)<14.)
            sel=np.array([j for j in sel if not (atom[j][6]==chain and atom[j][16]=='277'and atom[j][3]=='SG')])
            p=p0[sel];r=r0[sel];other=np.array([(atom[j][6]!=chain or atom[j][16]!='277')for j in sel])
            summary=[]
            for deg in range(-180,180,5):
                th=np.deg2rad(deg)
                new=t['CB']+v*np.cos(th)+np.cross(axis,v)*np.sin(th)+axis*np.dot(axis,v)*(1-np.cos(th))
                dd=p-new;dist=np.linalg.norm(dd,axis=1)
                bound=np.min(dist[other]/(1.8+r[other]))
                if bound<.78 and deg!=0:continue
                a=[exposed(np.ones(len(dd),bool),dd,r,k,pts)for k in (1.4,2.,3.)]
                summary.append([deg,bound,*a])
            for floor in (.78,.85):
                h=[m for m in summary if m[1]>=floor]
                zero=next(m for m in summary if m[0]==0)
                for i,probe in enumerate((1.4,2.,3.)):
                    vals=[m[2+i]for m in h]
                    rows.append([code,context,chain,floor,probe,zero[1],zero[2+i],len(h),sum(j>0 for j in vals),max(vals) if vals else None])
    write('site_a_rotation','pdb context chain floor radius fittedGap fittedArea accepted accessible largest_A2',rows)
if __name__=='__main__':run(Path(sys.argv[1]))

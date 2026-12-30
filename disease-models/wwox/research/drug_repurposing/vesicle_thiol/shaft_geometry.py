"""Descriptive F-D interface. Fixed rat-brain and human assemblies, not distinct animals."""
from tools_vt import *
import numpy as np
import gzip,re,json
def run(cache):
    paths=json.loads((cache/'human_paths.json').read_text())
    a,b=[paths[k]['pep']for k in ('ENST00000249289.5','ENST00000492758.1')]
    assert len(a)==119 and len(b)==147 and [i for i in range(len(a)) if b[:i]+b[i+28:]==a]==[52,53]
    out=[];contacts=[]
    for r in tsv('cif_models.tsv'):
        code=r['pdb']
        if code not in '6VQ6 6VQ7 6VQ8 6VQ9 6VQA 6VQB 6WM2 6WM3 6WM4'.split():continue
        path=cache/'pdb'/(code+'.cif.gz')
        assert sha(path)==r['sha256']
        xyz={'D':{},'F':{}};track={}
        with gzip.open(path,'rt')as f:
            for line in f:
                if ' polymer ' in line and ('subunit D\'' in line or 'subunit F\'' in line):
                    track[line.split()[0]]=re.search(r"subunit ([DF])'",line)[1]
                if not line.startswith('ATOM '):continue
                q=line.split()
                if q[7] not in track or q[3]!='CA':continue
                g=track[q[7]];pos=int(q[8])
                assert pos not in xyz[g]
                xyz[g][pos]=list(map(float,q[10:13]))
        if not all(xyz.values()):
            out.append((code,len(xyz['D']),len(xyz['F']),None,None,None,None,None,None))
            continue
        def coord(g):return np.array(sorted(xyz[g])),np.array([xyz[g][i] for i in sorted(xyz[g])])
        d,x=coord('D');m,y=coord('F')
        dist=np.linalg.norm(x[:,None,:]-y[None,:,:],axis=2)
        gaps=dist.min(0)
        out.append((code,len(d),len(m),min(m),max(m),gaps.min(),sum(gaps<=8),min(gaps[(m>=52)&(m<=54)],default=None),sum(dist.min(1)<=8)))
        for j,i in enumerate(m):
            contacts.append((code,i,d[dist[:,j].argmin()],gaps[j]))
    write('shaft_geometry','pdb D_sites F_sites F_first F_last closest_CA F_within8 insertion_region_min_CA D_within8',out)
    write('shaft_contact','pdb F_label_seq nearest_D_label_seq CA_angstrom',contacts)
if __name__=='__main__':run(Path(sys.argv[1]))

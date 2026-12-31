"""Static geometric accessibility only. Radius dependence does not measure ligand binding."""
from tools_vt import *
import numpy as np,gzip
configs=dict(zip('6WLW 9BRZ 9BRT 9BRA 9BRQ 9BRY 9BRU 9BRS 9BRR'.split(),'human_V0 WT_V0 WT1 WT2 WT3 null_V0 null1 null2 null3'.split()))
configs.update(dict(zip('6WM2 6WM3 6WM4 6VQ6 6VQ7 6VQ8 6XBY'.split(),'human_SidK1 human_SidK2 human_SidK3 rat_SidK1 rat_SidK2 rat_SidK3 bovine2'.split())))
def sphere(n):
    k=np.arange(n)
    z=1-(2*k+1)/n
    x=np.sqrt(1-z*z);t=k*np.pi*(3-np.sqrt(5))
    return np.array([x*np.cos(t),x*np.sin(t),z]).T
def exposed(x,delta,rads,R,points):
    # Probe rolls over sulfur of radius 1.80. Test clashes with all protein heavy atoms.
    d=np.linalg.norm(delta,axis=1)
    near=np.flatnonzero((d<rads+1.80+2*R)&(d>1e-5)&x)
    y=points*(R+1.8);keep=np.ones(len(y),bool)
    for k in near[np.argsort(d[near])]:
        keep&=y@delta[k] < ((R+1.8)**2+d[k]**2-(R+rads[k])**2)/2
        if not any(keep):break
    return keep.mean()*4*np.pi*(1.8+R)**2
def parse(x,id):
    txt=gzip.open(x,'rt').read().splitlines();atom=[];fields=[]
    unp={'6W':'P61421','9B':'P51863','6V':'Q5M7T6','6X':'P61420'}[id[:2]]
    for s in txt:
        if s.startswith('_em_3d_reconstruction.resolution '):res=float(s.split()[1])
        if ' UNP ' in s and unp in s:entity=int(s.split()[0])
        if s.startswith('_atom_site.'):fields.append(s.split()[0][11:])
        if s.startswith('ATOM '):
            a=s.split();assert len(a)==len(fields)
            if a[2]in ('C','S','O','N'):atom.append(a)
    for j,key in [(2,'type_symbol'),(3,'label_atom_id'),(5,'label_comp_id'),(7,'label_entity_id'),(8,'label_seq_id'),(10,'Cartn_x'),(16,'auth_seq_id')]:assert fields[j]==key
    sub=[i for i,a in enumerate(atom) if int(a[7])==entity and a[8]=='335' and a[5]=='CYS' and a[3]=='SG']
    a=sum(int(t[7])==entity and 328<=int(t[8])<=342 and t[3]=='CA' for t in atom)
    return res,entity,atom,sub,a
def run(d):
    sites=[];numbers=[];inputs=[];seq=[]
    for f in ('9606.fa','10090.fa','rat.fa'):
        inputs.append([f,sha(d/f)])
        for k in (d/f).read_text().split('>')[1:]:
            name,*parts=k.splitlines();s=''.join(parts)
            if not seq:ref=s[328:343]
            seq.append([f,name.split('|')[1],len(s),s[334:335]or '-',s.find(ref)+7 if ref in s else None])
    write('d1_ortholog','file accession aa residue335 aligned_position',seq)
    for key,label in configs.items():
        path=d/(key+'.cif.gz')
        inputs.append([path.name,sha(path)])
        res,ent,atom,inds,num=parse(path,key)
        assert len(inds)<=1
        if not inds:
            numbers.append([key,label,res,ent,num,None,None,None,None]);continue
        i=inds[0];target=atom[i]
        p=np.array([t[10:13]for t in atom],float)
        r=np.array([dict(C=1.70,N=1.55,O=1.52,S=1.80)[t[2]]for t in atom])
        same=np.array([t[6]==target[6]for t in atom])
        delta=p-p[i];ds=np.linalg.norm(delta,axis=1)
        z=np.argmin(np.where(same,np.inf,ds))
        numbers.append([key,label,res,ent,num,target[6],target[16],atom[z][6],ds[z]])
        for n in (8192,65536):
            pts=sphere(n)
            for radius in (1.2,1.4,2.,3.):
                a,b=[exposed(k,delta,r,radius,pts) for k in (same,np.ones(len(p),bool))]
                assert b<=a+1e-8
                sites.append([key,label,n,radius,a,b,a-b])
    write('d1_access','pdb context points probe_A isolated_A2 complex_A2 difference',sites)
    write('d1_site','pdb context resolution_A entity local_CA_of15 chain author_number closest_chain distance_A',numbers)
    write('d1_inputs','source sha256',inputs)
if __name__=='__main__':run(Path(sys.argv[1]))

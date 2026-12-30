"""Distance audit for deposited coordinate sets. Only applies to the indexed CIF layouts."""
from tools_vt import *
import math,gzip,itertools
from collections import defaultdict, Counter
ids='6XBW 6XBY 6WM2 9BRB 9BRC 9BRD 25YJ'.split()
sites=[32,138,240,254,277,394,532]
import json
def universe(root):
    by_pdb={}
    for accession in ['P31404','P38606','P50516','D4A133']:
        fn=root/'pdb'/(accession+'.json')
        info=json.loads(fn.read_text())
        for cross in info['uniProtKBCrossReferences']:
            if cross['database']!='PDB':continue
            k=cross['id']
            assert k not in by_pdb
            by_pdb[k]=[accession,sha(fn)]
    by_pdb['25YJ']=['rat_V1_added',None]
    return by_pdb

def read(path):
    atoms=defaultdict(dict);secondary={};adp=[];res=None;fields=[];titles=[]
    with gzip.open(path,'rt')as f:
        for line in f:
            if line.startswith('_atom_site.'):fields.append(line.split()[0].split('.')[1])
            if line.startswith('_em_3d_reconstruction.resolution '):res=float(line.split()[1])
            if line.startswith('_struct.title '):titles.append((line.strip().split(None,1)[-1] if len(line.split())>1 else next(f)).strip().strip("';"))
            if line.startswith('disulf') and ' disulf ' in line:
                v=line.split()
                assert v[19]==v[22]=='CYS'
                secondary[v[18],int(v[20]),v[21],int(v[23])]=float(v[-3])
            if not line.startswith(('ATOM ','HETATM ')):continue
            v=line.split()
            assert len(v)==len(fields) and v[-1]=='1' and v[4]=='.' and v[9]=='?'
            name=v[3];residue=v[5];n=int(v[16]);chain=v[18];xyz=tuple(map(float,v[10:13]))
            if residue=='ADP' and v[2]!='H':adp.append(xyz)
            if residue in ('CYS','SER') and name in ('CA','CB','SG'):
                assert name not in atoms[chain,n,residue]
                atoms[chain,n,residue][name]=xyz
    assert fields[3:6]==['label_atom_id','label_alt_id','label_comp_id']
    assert fields[10:13]==['Cartn_x','Cartn_y','Cartn_z']
    assert fields[16:19]==['auth_seq_id','auth_comp_id','auth_asym_id']
    return res,atoms,adp,secondary,' '.join(titles)

def dd(a,b,site):
    if site in a and site in b:return math.dist(a[site],b[site])
def main(root):
    controls=[];d=[];inventory=[];context=[]
    all_models=universe(root)
    for pdb,data in sorted(all_models.items()):
        path=root/'pdb'/(pdb+'.cif.gz')
        res,atoms,adp,bonds,title=read(path)
        inventory.append((pdb,title,res,len(adp),len(bonds),sha(path),'initial' if pdb in ids else 'extension',*data))
        for (c,i,k,j),value in bonds.items():
            a,b=atoms[c,i,'CYS'],atoms[k,j,'CYS']
            sg=dd(a,b,'SG')
            assert abs(sg-value)<.005
            controls.append((pdb,c,i,k,j,dd(a,b,'CA'),dd(a,b,'CB'),sg,value))
        chains=sorted(c for c,n,g in atoms if n==532 and g=='CYS' and (c,240,'CYS')in atoms)
        assert len(chains)==3,(pdb,chains)
        for chain in chains:
            group={}
            for i in sites:
                aa='SER' if i==138 and data[0] in ('P50516','D4A133','rat_V1_added') else 'CYS'
                a=atoms.get((chain,i,aa),{})
                group[i]=a
                context.append([pdb,chain,i,aa,','.join(sorted(a)),min((math.dist(t,a['CB']) for t in adp),default=None) if 'CB' in a else None])
            for i,j in [(254,532),(277,532),(240,254),(254,277),(138,254)]:
                a,b=group[i],group[j]
                ca,cb,sg=[dd(a,b,z)for z in ('CA','CB','SG')]
                d.append((pdb,chain,i,j,ca,cb,sg,min((math.dist(t,a['CB']) for t in adp),default=None) if 'CB' in a else None,
                          max(0.,cb-(2*1.85+2.10)) if cb is not None else None))
    write('cif_models','pdb title resolution_A adp_atoms reported_ss sha256 phase link linked_json_sha256',inventory)
    write('ss_controls','pdb chain1 site1 chain2 site2 CA CB SG reported_SG',controls)
    write('mapped_sites','pdb chain site expected atoms min_CB_to_ADP',context)
    write('distances','pdb chain site1 site2 CA CB SG min_CB1_to_ADP min_CB_shift_for_link',d)
if __name__=='__main__':main(Path(sys.argv[1]))

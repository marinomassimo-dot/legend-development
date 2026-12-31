"""Direct protein-sequence identity test, restricted to published annotations."""
from tools_vt import *
import numpy as np,json,gzip,re
def run(files,folder):
    refs={};rows=[];out=[]
    for name in ['ntn3','tbc']:
        f=folder/(name+'.fa')
        for h in f.read_text().split('>')[1:]:
            label,*seq=h.splitlines()
            protein=''.join(seq);accession=label.split('|')[1]
            refs[accession]=protein
            rows.append([name,accession,len(protein),sha(f),hashlib.sha256(protein.encode()).hexdigest()])
    write('reference_proteins','group accession residues file_sha256 protein_sha256',rows)
    raw=json.loads((folder/'panel/mouse_paths.json').read_text())
    d={k:b for k,b in raw.items()if b['g']=='TBC1D24'}
    for t,b in d.items():
        u=b.get('pep','')or''
        match=[k for k,v in refs.items() if u==v]
        out.append([t,b['gid'],b['biotype'],len(u),min(e[0]for e in b['exon']),max(e[1]for e in b['exon']),int(b['complete']),','.join(match)])
    write('netrin_paths','tx gene annotation residues first last complete exact_match',out)
    ntn={t for t,b in d.items()if b.get('pep')==refs['Q9R1A3']}
    assert ntn=={'ENSMUST00000024931.4'}
    sel={'all':set(d),'without_Ntn3':set(d)-ntn,'Ntn3':ntn,'coding_pair':{t for t,b in d.items()if b['complete'] and len(b['pep'])in(555,561)},'long':{t for t,b in d.items()if b['complete'] and len(b['pep'])==561},'short':{t for t,b in d.items()if b['complete'] and len(b['pep'])==555}}
    sel['others']=sel['without_Ntn3']-sel['coding_pair']
    profile=[];tests=[]
    for acc,prefix in [('GSE158681',[('Syn_H','S_Ctrl_','S_KO_'),('Nestin_H','N_Ctrl_','N_KO_'),('global_H','WT_','KO_')]),('GSE158682',[('Syn_C','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
        fn=next((files/'geo'/acc).glob('*TPM_Table.txt.gz'))
        with gzip.open(fn,'rt')as f:
            data=csv.reader(f,delimiter='\t');names=next(data)[3:]
            val={a[0]:np.array(a[3:],float) for a in data if a[0] in d}
        assert val.keys()==d.keys()
        for site,c,k in prefix:
            ii=[j for p in (c,k) for j,a in enumerate(names)if a.startswith(p)]
            nc=sum(a.startswith(c)for a in names)
            group=np.arange(len(ii))<nc
            for key,ids in sel.items():
                x=sum(val[t]for t in sorted(ids))[ii]
                xx=sum(val[t]for t in sorted(d))[ii]
                for i,j in enumerate(ii):profile.append([site,key,names[j],x[i],x[i]/xx[i]])
                def effect(ok):
                    ctrl=x[ok&group].mean()
                    return x[ok&~group].mean()/ctrl if ctrl else np.nan
                z=effect(np.ones(len(x),bool));omit=[effect(np.arange(len(x))!=i)for i in range(len(x))]
                tests.append([site,key,x[group].mean(),x[~group].mean(),z,min(omit),max(omit),np.mean(x[group]/xx[group]),np.mean(x[~group]/xx[~group])])
    write('netrin_units','site component label TPM share',profile)
    write('netrin','site component ctrl_TPM ko_TPM fold omit_min omit_max share_c share_k',tests)
    ids=[]
    for f in sorted((files/'geo/GSE158684').glob('*features*'))+[next((files/'deepening_downloads/gse215425').glob('GSE215425_processed_*.gz'))]:
        with gzip.open(f,'rt')as h:
            obs=[a[:2]for a in csv.reader(h,delimiter='\t') if a[1].upper()in ('TBC1D24','NTN3')]
        ids.extend([[f.name,*a]for a in obs])
    write('netrin_labels','file id symbol',ids)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))

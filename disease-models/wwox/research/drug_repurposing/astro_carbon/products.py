"""Estimate complete coding and exact reference-peptide compatible pools. Never infer protein."""
import csv, gzip, hashlib, re, sys
from pathlib import Path
import numpy as np
from collections import defaultdict
P=Path(__file__).parent
sys.path.insert(0,str(P.parent/'gsh_entry'))
import entry as e
e.P=P
files=[]
def op(p):
    files.append([p.name,hashlib.sha256(p.read_bytes()).hexdigest()])
    return gzip.open(p,'rt')
def main(F,peptide):
    src=F/'coordination/GC_220_ISOFORMS_20261217/source'
    wanted=set('Slc13a3 Slc13a5 Slc38a3 Mpc1 Mpc2 Gpt2 Mut Pcx Glul Atp1a2 Mmaa Mcee Phgdh Psat1 Slc38a1 Slc38a2 Acsf2 Slc1a5 Slc7a6 Slc1a4 Pcca Pccb Slc25a11 Mdh2 Slc1a2 Slc1a3 Slc25a4 Slc25a5 Slc25a31 Slc25a24 Slc25a3 Atp5a1 Atp5b Etfa Etfb Etfdh Acadm Cs Vdac1 Tomm20 Ndufs1'.split())
    refs={}
    with op(src/'mouse_reference.gz') as f:
        for row in csv.reader(f,delimiter='\t'):
            g={'Mmut':'Mut','Pc':'Pcx'}.get(row[1],row[1])
            if g in wanted:refs[g]=row[0],row[-1]
    ann={}
    size=defaultdict(int)
    with op(src/'r92.gtf.gz') as f:
        for line in f:
            if 'gene_name "' not in line or line.split('gene_name "',1)[1].split('"',1)[0] not in wanted:continue
            if '\ttranscript\t' not in line and '\texon\t' not in line:continue
            a=dict(re.findall(r'(\w+) "([^"]+)"',line))
            key=a['transcript_id']+'.'+a['transcript_version']
            if '\texon\t' in line:
                r=line.split('\t')
                size[key]+=int(r[4])-int(r[3])+1
            else:
                complete=a['transcript_biotype']=='protein_coding' and 'cds_start_NF' not in line and 'cds_end_NF' not in line
                ann[key]=a['gene_name'],a['transcript_biotype'],complete
    seq=defaultdict(str)
    with op(peptide) as f:
        for r in f:
            if r.startswith('>'):
                m=re.search(r'transcript:(\S+)',r)
                k=m[1] if m else None
            elif k in ann:seq[k]+=r.strip()
    rows=[]
    for t,(g,kind,full) in sorted(ann.items()):
        code,ref=refs.get(g,('NA',''))
        exact=bool(ref and full and seq[t]==ref)
        rows.append([g,t,kind,size[t],int(full),len(seq[t]),code,len(ref),int(exact)])
    e.save('annotation','gene transcript type nt complete aa ref ref_aa exact',rows)
    summary=[]
    for label,acc,c,l in [('Syn_H','GSE158681','S_Ctrl_','S_KO_'),('Syn_C','GSE158682','CRTX_S_Ctrl_','CRTX_S_KO_')]:
        with op(next((F/'geo'/acc).glob('*TPM_Table.txt.gz'))) as f:
            reader=csv.reader(f,delimiter='\t')
            labs=next(reader)[3:]
            obs={}
            for r in reader:
                if r[0] not in ann:continue
                assert size[r[0]]==int(r[1])
                obs[r[0]]=np.array(r[3:],float)
        assert set(obs)==set(ann)
        ref=[i for i,k in enumerate(labs) if k.startswith(c)]
        ko=[i for i,k in enumerate(labs) if k.startswith(l)]
        for g in sorted(wanted):
            for rule,col in [('all',None),('complete',4),('exact',8)]:
                sel=[r[1] for r in rows if r[0]==g and (col is None or r[col])]
                if not sel:continue
                z=sum(obs[t] for t in sel)
                x,y=z[ref],z[ko]
                omissions=[np.delete(y,j).mean()/x.mean() for j in range(len(y)) if x.mean()>0]
                omissions.extend(y.mean()/np.delete(x,j).mean() for j in range(len(x)) if np.delete(x,j).mean()>0)
                summary.append([label,g,rule,len(sel),round(x.mean(),5),round(y.mean(),5),e.safe(y.mean(),x.mean()),len(omissions),
                                *([round(min(omissions),5),round(max(omissions),5)] if omissions else ['NA','NA'])])
    e.save('products','model gene rule transcripts ref_tpm loss_tpm ratio finite low high',summary)
    e.save('protein_inputs','file sha256',files)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))

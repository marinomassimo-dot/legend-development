"""Release-specific candidate translation audit. No protein inferred from transcript models."""
import annotation as annot
from iso import *
from tools_vt import write
from features import glist
import json,re,gzip
def recoding(gtf,tx):
    sec={}
    with gzip.open(gtf,'rt')as f:
        for l in f:
            if '\tSelenocysteine\t' not in l:continue
            r=l.strip().split('\t')
            a=dict(re.findall(r'(\w+) "([^"]+)"',r[-1]))
            t=a['transcript_id']+'.'+a['transcript_version']
            if t not in tx:continue
            sec.setdefault(t,set()).update(range(int(r[3]),int(r[4])+1))
    return sec

def recover(b,seq,ann):
    if not ann or not seq:return seq
    coords=sorted([p for left,right in b['CDS'] for p in range(left,right+1)],reverse=b['strand']=='-')
    pep=list(seq)
    for i,c in enumerate(seq):
        if c=='*' and b['cds'][3*i:3*i+3]=='TGA' and set(coords[3*i:3*i+3])<=ann:pep[i]='U'
    return ''.join(pep)

def build(files,old,cache):
    annot.wanted={g.upper() for g in glist}|set('SLC25A40 AFG3L2 G6PD SESN2 HBA-A1 HBA-A2 HBB-BS HBB-BT SLC4A1 KLF1 ALAS2 AHSP GYPA EPB42 CAR1 ERMAP GYP CATALASE'.split())
    rows=[]
    for species,gtf,fa in [('human',old/'gtf.99.gz',old/'cdna.99.gz'),('mouse',files/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz',files/'reference_ensembl_r92/Mus_musculus.GRCm38.cdna.all.fa.gz')]:
        tx=annot.parse(gtf,fa);sec=recoding(gtf,tx)
        for t,b in tx.items():
            cds=b.get('cds','')
            aa=''.join(amino.get(cds[i:i+3],'?')for i in range(0,len(cds),3)) if cds else ''
            aa=recover(b,aa,sec.get(t,set()))
            b['pep']=aa
            good=b.get('complete',False) and aa.startswith('M') and '*' not in aa and '?' not in aa
            rows.append([species,b['g'],t,b['biotype'],int(b['partial']),len(b['seq']),len(cds),int(good),len(aa)if good else None,
                         hashlib.sha256(aa.encode()).hexdigest()if good else None,aa.count('U')])
        (cache/(species+'_paths.json')).write_text(json.dumps(tx))
    write('path_inventory','species gene transcript kind partial_cdna_annotation bases coding_bases complete_model residues protein_digest annotated_sec',rows)
if __name__=='__main__':build(*map(Path,sys.argv[1:]))

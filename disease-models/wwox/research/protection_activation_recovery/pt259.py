"""Independent healthy lineage perturbation and sensitivity readout. Mouse data only.
Input study GSE294763. P17 mouse annotation in pinned GRCm38.92 supplies gene mapping.
"""
from pathlib import Path
from xml.etree import ElementTree as ET
import zipfile,itertools,csv,gzip,hashlib,sys,re
from statistics import median,mean
from interaction249 import dump
from collections import defaultdict
targets='SLC4A4 SLC4A7 SLC4A8 SLC4A10 SLC9A1 GJA1 GJB6 CAR2 CAR4 CAR14 SNX27 PPP3CA PPP3CB PPP3R1 PTBP1 PTBP2 RBFOX1 RBFOX2 RBFOX3 NOVA1 NOVA2 QKI MBNL1 MBNL2 WWOX NPTN KCNQ2 KCNQ3 KCNQ5 KCNJ11 ABCC8 HCN1 HCN2 SLC1A2 SLC1A3 GSR GLUL GCLC GCLM SLC7A11 SLC16A1 SLC16A7 GAD1 GAD2 SLC32A1 SLC38A3 ATP1A2 ATP1A3 SLC12A5 GABRA1'.split()
hashes={'PSI_matrix_sample':'a1585cad2766b92954aaeca0d5edf88e6d961ca619adef4e3f28bf57cdaa2887','TPM_CPM':'c7053e3b6174829e7b37c6aa506b69762a9ed94fb6e1c5a7137d486bdb06c42c'}
def rows(src,tag,num=1):
    p=src/('GSE294763_'+tag+'.xlsx')
    assert hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==hashes[tag]
    with zipfile.ZipFile(p)as z:
        ss=[''.join(line.itertext())for line in ET.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml'in z.namelist()else []
        with z.open(f'xl/worksheets/sheet{num}.xml')as f:
            for _,n in ET.iterparse(f):
                if n.tag.endswith('}row'):
                    v={}
                    for c in n.findall('{*}c'):
                        y=c.findtext('{*}v')
                        v[ord(c.get('r')[0])-65]=ss[int(y)] if c.get('t')=='s' else c.findtext('.//{*}t') if c.get('t')=='inlineStr' else y
                    yield [v.get(i)for i in range(8 if tag.startswith('PSI')else 7)]
                    n.clear()
def ids(cache):
    p=cache/'gtf.gz';assert hashlib.file_digest(p.open('rb'),'sha256').hexdigest()=='2d60a8dd1ce98c88dbd4419f40044ecd55f0faa644d2da233683f827641d4b6b'
    d={};coord={}
    with gzip.open(p,'rt')as f:
        for line in f:
            if '\tgene\t' not in line or 'gene_name "'not in line:continue
            g=line.split('gene_name "')[1].split('"')[0].upper()
            if g in targets:
                k=line.split('gene_id "')[1].split('"')[0];d[k]=g
                chrom,_,_,l,r,*rest=line.split('\t');coord[g]=('chr'+chrom,int(l),int(r))
    return d,coord
def run(src,cache,o):
    d,coord=ids(cache);out=[];tab=[];tot=cc=0;ok=0;large=0;missing=0
    positions=rows(src,'PSI_matrix_sample')
    h=next(positions)[2:];known=['WT_F_1','WT_F_2','WT_F_3','KO_F_1','KO_M_3','KO_M_4']
    assert sorted(h)==sorted(known)
    for k,pos,*obs in positions:
        if not pos or not pos.startswith('SE@'):continue
        tot+=1
        try:v=[float(obs[h.index(key)]) for key in known]
        except (ValueError,TypeError):continue
        if any(not (0<=i<=1)for i in v):continue
        a,b=v[:3],v[3:];delta=mean(b)-mean(a);cc+=1;large+=abs(delta)>.1
        _,chrom,coords,*extra=pos.split('@')
        if chrom not in {t[0]for t in coord.values()}:continue
        low,high=map(int,coords.split('-'))
        for g,(ch,l,r) in coord.items():
            if ch!=chrom or not (l<=low and high<=r):continue
            ix=pos=='SE@chr5@89232764-89232860@89228987-89234797'
            ok+=ix
            omit=[mean(b)-mean(a[:i]+a[i+1:]) for i in range(3)]+[mean(b[:i]+b[i+1:])-mean(a) for i in range(3)]
            tab.append([g,k,pos,int(ix),*v,mean(a),mean(b),delta,median(b)-median(a),min(omit),max(omit),b[0]-mean(a)])
    assert ok==1
    dump(o/'events259.tsv','overlap id event exact '+' '.join(known)+' mean_ctrl mean_cKO dMean dMedian omit_min omit_max female_only_dMean',tab)
    dump(o/'panel259.tsv','cassette complete abs_change_gt_point1',[[tot,cc,large]])
    for sheet,label in enumerate(['TPM','CPM'],1):
        m=rows(src,'TPM_CPM',sheet);h=next(m)[1:];assert sorted(h)==sorted(known)
        done=set()
        for k,*v in m:
            if k not in d:continue
            done.add(d[k]);a,b=([float(v[h.index(t)])for t in g]for g in (known[:3],known[3:]))
            out.append([d[k],k,label,*a,*b,mean(a),mean(b),mean(b)/mean(a)if mean(a)>0 else 'NA'])
        for g in sorted(set(targets)-done):out.append([g,'NA',label,*['NA']*9])
    dump(o/'sorted259.tsv','gene id layer '+' '.join(known)+' mean_ctrl mean_cKO cKO_over_ctrl',out)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))


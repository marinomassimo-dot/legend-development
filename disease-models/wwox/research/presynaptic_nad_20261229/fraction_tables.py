"""Aggregate protein cross-checks. Use published coefficients, never count a repeated result twice."""
from sheet import sheets
from pathlib import Path
import collections, csv, hashlib, io, re, sys, zipfile

panel='WWOX SARM1 NAMPT NMNAT1 NMNAT2 NMNAT3 NADSYN1 NMRK1 NMRK2 NAPRT QPRT NADK CD38 BST1 PARP1 PARP2 PNP SIRT1 SIRT2 NUDT12 FKBP8 ENPP1 NT5E MAP3K12 MAP3K13 STMN2 SLC25A51 CKB VAMP2 SYN1 SYT1 SYP SNAP25 DLG4 HOMER1 CAMK2A ALDH1L1 AQP4 MBP GFAP'.split()
def emit(path,cols,records):
    with open(path+'.tsv','w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(cols.split())
        for row in records:
            # Explicitly mark unavailable trailing fields to preserve the table width.
            values=list(row)
            if values[-1] in (None, ''): values[-1]='NA'
            w.writerow(values)
def rows(data):
    result={}
    for k,v in data.items():
        col,i=re.match(r'([A-Z]+)(\d+)',k).groups()
        result.setdefault(int(i),{})[col]=v
    return result
def book(root,name):
    b=(root/name).read_bytes()
    print(name,hashlib.sha256(b).hexdigest())
    if name.endswith('.zip'):b=zipfile.ZipFile(io.BytesIO(b)).read('PRIDE-SDRF/PRIDE-SDRF.xlsx')
    for j,(title,d) in enumerate(sheets(b)):
        yield j, title, rows(d)
def maskgene(text):
    return text.split(' ')[0].upper() if text else '-'
def rounded(x):
    try:return f'{float(x):.6g}'
    except (ValueError,TypeError):return x
def labels(cache):
    r=list(book(cache,'PRIDE-SDRF.zip'))[1][2]
    labs={v['K'].removesuffix('.raw'):v['A'] for i,v in r.items() if i>=2}
    assert len(labs)==70 and len(set(labs.values()))==70
    return labs
def run(cache):
    support=[]
    for j,t,r in book(cache,'SampleAnnotation.xlsx'):
        if j not in (2,4):continue
        samples=collections.defaultdict(set)
        for i,v in r.items():
            if i==1:continue
            k=tuple(v[a] for a in ('CD' if j==2 else 'GFC'))
            samples[k].add(v['A'])
        for k,runs in sorted(samples.items()):support.append((t,'_'.join(k),len(runs)))
    raw=set(x['source name'].removesuffix('.raw') for x in csv.DictReader(open(cache/'PXD054879_community_annotated.sdrf.tsv'),delimiter='\t'))
    labs=labels(cache)
    for k in ('P2','P3'):
        ids={run for run,label in labs.items() if k in label}
        support.extend([('PXD054879','original_'+k,len(ids)),('PXD054879','linked_community_'+k,len(ids&raw))])
    emit('run_audit','annotation grouping distinct_files',support)
    data=[]
    for num in (2,4,5):
        for j,t,r in book(cache,f'mmc{num}.xlsx'):
            if (num==2 and j) or (num==5 and not j):continue
            found=set()
            for i,v in r.items():
                if i==1:continue
                g=maskgene(v.get('C' if num==5 else 'B'))
                if g not in panel:continue
                if num==5:blocks=['DEJULM']
                elif num==4 and j:blocks=['CDIXKL']
                elif num==4:blocks=['CDE','FGH','IJK']
                else:blocks=['DEF','GHI','JKL','MNO','PQR','STU','VWX']
                for block in blocks:
                    b=[v.get(col,'') for col in block]
                    if not b[0] or not b[1]:continue
                    record=(g,v.get('A',''),*map(rounded,b))
                    if record in found:continue
                    found.add(record)
                    data.append([num,j+1,i,*record,*(['']*3 if len(block)==3 else [])])
    emit('celltype_protein','table sheet row symbol protein contrast log2FC adjusted_p FC_filtered_adj_if_separate missing imputed',data)
    source='41467_2025_63119_MOESM4_ESM.xlsx'
    proteins={}
    contrasts=[]
    for j,t,r in book(cache,source):
        if j not in (0,2,4,5):continue
        values=collections.defaultdict(list)
        for i,v in r.items():
            if i<=6:continue
            label=v.get('B' if j in (2,5) else 'C','').upper()
            genes={a.strip() for a in re.split('[;,]',label)}-{''}
            for g in genes:
                n=int(v['C' if j in (2,5) else 'D'])
                if len(genes)==1:values[g].append(n)
                if g not in panel:continue
                pairs={0:['EHK','FIL','GJM'],2:['DEF','GHI','JKL','MNO'],4:['EKQ','FLR','GMS','HNT','IOU','JPV'],5:['DEF','GHI','JKL','MNO']}[j]
                for b in pairs:
                    contrasts.append([j+1,i,g,len(genes),n,r[6][b[0]],*[rounded(v.get(col,'')) for col in b]])
        proteins[j]=values
    emit('hippocampal_protein','sheet row symbol symbols_per_group peptides contrast log2FC q reported_flag',contrasts)
    seen=[]
    for a,b,scope in [(0,4,'region'),(2,5,'layer')]:
        ts,sy=proteins[a],proteins[b]
        for g in panel:
            peers=[x for x,v in ts.items() if x not in panel and len(v)==1 and v==ts.get(g)]
            seen.append([scope,g,len(ts.get(g,[])),max(ts.get(g,[]),default=''),len(sy.get(g,[])),max(sy.get(g,[]),default=''),len(peers),sum(x in sy for x in peers)])
    emit('peptide_support','scope symbol n_tissue_groups tissue_peptides_max n_syn_groups syn_peptides_max comparators_exact_tissue_peptides in_syn',seen)
if __name__=='__main__':run(Path(sys.argv[1]))

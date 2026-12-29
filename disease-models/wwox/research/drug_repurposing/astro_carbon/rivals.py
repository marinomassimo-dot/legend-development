"""Non-WWOX context checks. Family-level, no pooling across hemisphere or assay."""
from collections import defaultdict
from pathlib import Path
import numpy as np
import csv, gzip, hashlib, sys, re, openpyxl
P=Path(__file__).parent
sys.path.insert(0,str(P.parent/'gsh_entry'))
import entry as e
e.P=P
inputs=[]
def source(p):
    inputs.append([p.name,hashlib.sha256(p.read_bytes()).hexdigest()])
    return p
targets="""Slc6a11 Slc6a1 Slc6a13 Abat Aldh5a1 Adora1 Slc13a3 Slc13a5 Atp1a2 Atp1a1 Atp1b2 Slc1a2 Slc1a3 Mmaa Mmab Mut Pcca Pccb Mcee
Pcx Gpt Gpt2 Gfap Vim Igfbp2 Glul Slc38a3 Slc38a1 Slc38a2 Slc38a5 Acsf2 Etfa Etfb Etfdh Acadsb Slc7a6 Slc7a5 Slc7a10 Slc3a2 Srr Phgdh Psat1 Slc1a4 Slc1a5 Slc25a11
Slc25a10 Slc25a1 Mpc1 Mpc2 Aqp4 Aldh1l1 Sox9 Gja1 Aldoc S100b Itpr2 Gpc5 Mdh2 Wwox""".split()
controls='Aqp4 Aldh1l1 Sox9 Gja1 Aldoc S100b Itpr2 Gpc5'.split()
def norm(g):return {'Mmut':'Mut'}.get(g,g)
def panels(values):
    z={g:x for g,x in values.items() if g in targets}
    if all(g in z and min(z[g])>0 for g in controls):
        ast=np.exp(np.log([z[g] for g in controls]).mean(axis=0))
        for g in ['Slc13a3','Slc13a5','Atp1a2','Mmaa','Mpc1','Mpc2','Gpt2','Pcx','Mut','Glul','Slc38a3']:
            if g in z:z[g+'/markers']=z[g]/ast
    return z
def compare(name,ref,arm,z):
    for g,v in sorted(z.items()):
        x,y=v[ref],v[arm]
        omit=[np.delete(y,j).mean()/x.mean() for j in range(len(y)) if x.mean()>0]
        omit.extend(y.mean()/np.delete(x,j).mean() for j in range(len(x)) if np.delete(x,j).mean()>0)
        yield [name,g,len(x),len(y),round(float(x.mean()),5),round(float(y.mean()),5),e.safe(y.mean(),x.mean()),len(omit),
               *([round(float(min(omit)),6),round(float(max(omit)),6)] if omit else ['NA','NA'])]
def summarize(label,labs,values,spec):
    # CPM and median ratio normalized. All-zero features excluded for the latter.
    count=np.asarray(list(values.values()),float)
    assert np.isfinite(count).all() and (count>=0).all()
    for name,c,k in spec:
        ref=[i for i,t in enumerate(labs) if t.startswith(c)]
        arm=[i for i,t in enumerate(labs) if t.startswith(k)]
        assert 2<=len(ref)<=3 and len(arm)==3 and not set(ref)&set(arm)
        selected=count[:,ref+arm]
        pos=selected[(selected>0).all(axis=1)]
        sf=np.median(pos/np.exp(np.mean(np.log(pos),axis=1))[:,None],axis=0)
        for tag,d in [('cpm',selected.sum(axis=0)/1e6),('med',sf)]:
            z=panels({g:v[ref+arm]/d for g,v in values.items() if g in targets})
            yield from compare(label+'_'+name+'_'+tag,list(range(len(ref))),list(range(len(ref),len(ref)+len(arm))),z)
def injury(base,F):
    book=openpyxl.load_workbook(source(base/'GSE237321_counts_all_samples.xlsx'),read_only=True,data_only=True)
    rd=book.worksheets[0].values
    labs=next(rd)[1:]
    v=defaultdict(lambda:np.zeros(len(labs)))
    for row in rd:v[norm(row[0])]+=np.array(row[1:],float)
    for typ in ('IP','input'):
        yield from summarize('237321',labs,v,[(typ+'_KA_PBS','PBS_'+typ+'_','KA_'+typ+'_'),
                                          (typ+'_PBS_AAV','AAV-Control_'+typ+'_','PBS_'+typ+'_'),
                                          (typ+'_KA_AAV','AAV-Control_'+typ+'_','KA_'+typ+'_')])
    gene={}
    with gzip.open(source(F/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz'),'rt') as f:
        for line in f:
            if '\tgene\t' not in line or 'gene_name "' not in line:continue
            gene[line.split('gene_id "')[1].split('"')[0]]=line.split('gene_name "')[1].split('"')[0]
    for acc,side in [('138100','R'),('153976','L')]:
        with gzip.open(source(next(base.glob('GSE'+acc+'*counts*.txt.gz'))),'rt') as f:
            rd=csv.reader(f,delimiter='\t')
            labs=next(rd)[1:]
            v=defaultdict(lambda:np.zeros(len(labs)))
            for row in rd:
                k=gene.get(row[0].split('.')[0],row[0])
                v[norm(k)]+=np.array(row[1:],float)
        for label in ('n','p'):
            yield from summarize(acc,labs,v,[(label,'S'+side+label+'_','K'+side+label+'_')])
def age(base):
    with gzip.open(source(base/'GSE272573_all_TPM.csv.gz'),'rt') as f:
        rd=csv.reader(f)
        labs=next(rd)[2:-1]
        z=defaultdict(lambda:np.zeros(len(labs)))
        for r in rd:
            if 'NA' in r[2:-1]:
                assert r[-1] not in targets
                continue
            z[norm(r[-1])]+=np.array(r[2:-1],float)
    with (P/'markers.tsv').open() as f:
        marks=list(csv.DictReader(f,delimiter='\t'))
    ages={k:[i for i,t in enumerate(labs) if t.startswith(k+'_')] for k in ['P7','P14','P21','P28','P60']}
    assert list(map(len,ages.values()))==[4,4,3,3,3]
    stage=[]
    for r in marks:
        if r['gene'] not in z:continue
        means=[np.mean(z[r['gene']][I]) for I in ages.values()]
        stage.append([r['stage'],r['gene'],*np.round(means,5),int((means[3]>means[0]) if r['stage']=='late' else (means[3]<means[0]))])
    e.save('holdout','prediction gene P7 P14 P21 P28 P60 agrees_P28_P7',stage)
    for ref,loss in [('P7','P14'),('P14','P21'),('P14','P28'),('P7','P28')]:
        yield from compare('272573_'+loss+'_'+ref,ages[ref],ages[loss],panels(z))
if __name__=='__main__':
    a=list(injury(Path(sys.argv[2]),Path(sys.argv[1])))+list(age(Path(sys.argv[3])))
    e.save('rivals','contrast gene n_ref n_arm mean_ref mean_arm ratio omissions low high',a)
    e.save('rival_inputs','name sha256',inputs)

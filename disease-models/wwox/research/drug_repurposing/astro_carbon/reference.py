"""Non-WWOX stage and compartment controls, no raw data distributed."""
from pathlib import Path
import numpy as np
import csv, sys, gzip, hashlib, zipfile, re
import xml.etree.ElementTree as ET
from collections import defaultdict
P=Path(__file__).parent
sys.path.insert(0,str(P.parent/'gsh_entry'))
import entry as e
e.P=P
inputs=[]
def source(p):
    inputs.append([p.name,hashlib.sha256(p.read_bytes()).hexdigest()])
    return p
def norm(g):
    g=g.capitalize()
    return {'Mmut':'Mut','Pc':'Pcx','Fh':'Fh1'}.get(g,g)
def trap(base):
    with gzip.open(source(base/'GSE192490_data_Counts.tsv.gz'),'rt') as f:
        reader=csv.reader(f,delimiter='\t')
        labs=next(reader)[1:]
        data=defaultdict(lambda:np.zeros(len(labs)))
        for r in reader:
            data[norm(r[0].split('|')[-1])]+=np.array(r[1:],float)
    assert len(labs)==len(set(labs))==53
    total=sum(data.values())
    bins={s+age:[i for i,l in enumerate(labs) if l.split('-')[0]==s+age] for s in 'MF' for age in ['1','4','7','14','35','A']}
    assert sum(map(len,bins.values()))==53
    return bins,{g:1e6*x/total for g,x in data.items()}
def ribo(base):
    # First symbol per annotation, sum RefSeq transcript FPKM. No raw units compared between studies.
    with zipfile.ZipFile(source(base/'GSE161398_FPKM_MasterTable_Development.xlsx')) as z:
        strings=[''.join(s.itertext()) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        data=defaultdict(lambda:np.zeros(19))
        with z.open('xl/worksheets/sheet1.xml') as sheet:
            for _,el in ET.iterparse(sheet,events=('end',)):
                if not el.tag.endswith('}row'):continue
                row=['0']*22
                for c in el:
                    i=ord(c.attrib['r'][0])-65
                    v=c.findtext('{*}v')
                    if v is not None:row[i]=strings[int(v)] if c.attrib.get('t')=='s' else v
                if row[2]=='Transcript':labs=row[3:]
                else:data[norm(row[1].split('|')[0])]+=np.array(row[3:],float)
                el.clear()
    bins={k:[i for i,l in enumerate(labs) if l.split('_')[0]==k] for k in ('P7','P14','P28','P120')}
    for k,j in list(bins.items()):
        bins[k]=[i for i in j if '_IN' not in labs[i]]
        bins[k+'input']=[i for i in j if '_IN' in labs[i]]
    assert list(map(len,bins.values()))==[3,4,5,3,1,1,1,1]
    return bins,data
def human(base):
    with gzip.open(source(next((base/'GSE73721').glob('*.csv.gz'))),'rt') as f:
        rd=csv.reader(f)
        labs=next(rd)
        # Restrict to regional reference groups. Never export single donor values.
        bins={'fetal':[i for i,l in enumerate(labs) if 'Fetal ctx' in l],
              'postnatal':[i for i,l in enumerate(labs) if re.fullmatch(r'\d+yo ctx (?:\d+ )?astro',l)]}
        assert [len(x) for x in bins.values()]==[6,12]
        data={norm(r[0]):r for r in rd}
    return bins,data
def hpa(base):
    out=[]
    with zipfile.ZipFile(source(next((base/'HPA_single_nuclei').glob('*.zip')))) as z:
        with z.open(z.namelist()[0]) as stream:
            next(stream)
            for row in stream:
                _,g,cell,n=row.decode().strip().split('\t')
                if norm(g) in genes and cell in ('astrocytes','ca1-3 excitatory','dentate gyrus excitatory','pericytes','vascular endothelial cells','oligodendrocytes','cge derived interneurons','choroid plexus epithelial cells'):
                    out.append([norm(g),cell,n])
    e.save('reference_hpa','gene cluster nCPM',out)
def mouse(base):
    import xlrd
    data=defaultdict(list)
    for k in ['Astrocyte','Neuron','Endothelial','OPC','MO']:
        for p in sorted((base/'GSE52564_raw').glob('*_'+k+'*.xls.gz')):
            sh=xlrd.open_workbook(file_contents=gzip.open(source(p)).read()).sheet_by_index(0)
            data[k].append({norm(str(g)):x for g,x in zip(sh.col_values(0)[1:],sh.col_values(1)[1:])})
        assert len(data[k])==2
    return {k:[i*2,i*2+1] for i,k in enumerate(data)},{g:[d.get(g,np.nan) for v in data.values() for d in v] for g in genes}
def stats(label,bins,val):
    for g in sorted(genes.intersection(val)):
        for age,I in bins.items():
            x=np.array([val[g][i] for i in I],float)
            if np.isfinite(x).all():
                yield [label,age,g,len(x),*[round(float(y),6) for y in (x.mean(),np.median(x),x.min(),x.max())]]
def marker_list(a,b):
    # Developmental selectivity must agree in both sexes and both cortical studies.
    # No WWOX expression results enter the ranking. Inputs in the visual series are single libraries.
    skip=genes|set(' '.join(e.tags.values()).split())
    tb,ta=a
    rb,ra=b
    hits=[]
    for g in sorted((set(ta)&set(ra))-skip):
        if g.startswith(('Mt-','Rpl','Rps','Gm','Hbb','Hba','Hist')):continue
        x={k:float(np.mean(ta[g][I])) for k,I in tb.items()}
        y={k:float(np.mean(ra[g][I])) for k,I in rb.items()}
        if min(x['M7'],x['F7'],x['M35'],x['F35'])<3 or min(y['P7'],y['P28'])<1:continue
        if min(y[i]-1.5*y[i+'input'] for i in ('P7','P14','P28'))<0:continue
        z=np.log2([x['M35']/x['M7'],x['F35']/x['F7'],y['P28']/y['P7']])
        if min(z)>0:mode,score='late',min(z)
        elif max(z)<0:mode,score='early',-max(z)
        else:continue
        hits.append((mode,g,score,*z))
    rows=[]
    for mode in ('early','late'):
        for i,r in enumerate(sorted((row for row in hits if row[0]==mode),key=lambda r:-r[2])[:60],1):
            rows.append([*r[:2],i,*np.round(r[2:],5)])
    e.save('markers','stage gene rank weakest_abs_log2 M35_over_M7_log2 F35_over_F7_log2 P28_over_P7_log2',rows)
if __name__=='__main__':
    root=Path(sys.argv[1])/'geo'
    base=Path(sys.argv[2])
    with (P/'matched.tsv').open() as f:
        genes={r['gene'] for r in csv.DictReader(f,delimiter='\t')}
    tr=trap(base)
    rib=ribo(base)
    marker_list(tr,rib)
    rows=[]
    for label,series in [('cortical_TRAP',tr),('visual_RiboTag',rib),('human_ctx',human(root)),('mouse_ctx',mouse(root))]:
        rows.extend(stats(label,*series))
    e.save('reference','series group gene n mean median minimum maximum',rows)
    hpa(root)
    e.save('external','file sha256',inputs)

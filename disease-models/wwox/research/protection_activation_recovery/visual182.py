"""Public visual cortex junction sensitivity, GSE77243 / recount3 SRP068931.
python3 visual182.py CACHE OUT [--fetch]
"""
from iso181 import Path, gzip, csv, sys, np, digest, write_table
from local182 import channels
import urllib.request,shutil
from itertools import product

study='SRP068931'
# GRCm38 closed introns in genomic order, all on the minus strand.
introns={
'Grin1_N1_left':(25311406,25313427),
'Grin1_N1_right':(25310476,25311342),
'Grin1_N1_skip':(25310476,25313427),
'Grin1_C1_left':(25294549,25295791),
'Grin1_C1_right_long':(25292485,25294437),
'Grin1_C1_right_short':(25292129,25294437),
'Grin1_C1_skip_long':(25292485,25295791),
'Grin1_C1_skip_short':(25292129,25295791),
'Grin1_extra_in':(25292126,25294437),
'Grin1_extra_out':(25292126,25295791),
'Grin1_constant':(25298314,25298393),
'Srr_U_left':(74919663,74925618),
'Srr_U_right171':(74913133,74919436),
'Srr_U_right172':(74913134,74919436),
'Srr_U_skip':(74913134,74925618),
'Srr_A_left':(74909769,74910200),
'Srr_A_right':(74909206,74909693),
'Srr_A_skip':(74909206,74910200),
'Srr_constant':(74911147,74911268)}
clock=('0hr','1hr','3hr','7.5hr','Standard')
order=('Emx','Gad2','PV','SST','VIP')
root=Path(__file__).parent

def collect(d):
    base='https://recount-opendata.s3.amazonaws.com/recount3/release/mouse/data_sources/sra/'
    for item in (root/'visual182.sha256').read_text().splitlines():
        sha,name=item.split()
        part='junctions' if '.junctions.' in name else 'metadata'
        url=base+part+'/31/'+study+'/'+name
        if name=='77243.gz':
            url='https://ftp.ncbi.nlm.nih.gov/geo/series/GSE77nnn/GSE77243/matrix/GSE77243_series_matrix.txt.gz'
        if '--fetch' in sys.argv and not (d/name).exists():
            with urllib.request.urlopen(url,timeout=140) as f, (d/name).open('wb') as g:
                shutil.copyfileobj(f,g)
        assert digest(d/name)==sha,name

def load(d):
    with gzip.open(d/'77243.gz','rt') as f:raw=list(csv.reader(f,delimiter='\t'))
    def info(head,pattern):
        line,=[r[1:] for r in raw if r and r[0]=='!Sample_'+head and pattern in r[1]]
        return line
    srx=[x.split('=')[-1] for x in info('relation','SRX')]
    labels={a:(b.split(': ')[1],c.split(': ')[1],e) for a,b,c,e in zip(srx,info('characteristics_ch1','cre line:'),info('characteristics_ch1','light exposure:'),info('geo_accession','GSM'))}
    file=lambda x:next(d.glob('sra.'+x+'.'+study+'.*.gz'))
    with gzip.open(file('sra'),'rt') as f:
        rail={r['rail_id']:(r['experiment_acc'],r['external_id']) for r in csv.DictReader(f,delimiter='\t')}
    def read(ex):return gzip.open(d/('sra.junctions.'+study+'.ALL.'+ex+'.gz'),'rt')
    with read('ID') as f:meta=[rail[l.strip()] for l in list(f)[1:]]
    assert len(set(m[0] for m in meta))==len(meta)==75 and set(m[0] for m in meta)==set(labels)
    groups=[labels[m[0]] for m in meta]
    ix={(y,x):np.array([i for i,(a,b,_) in enumerate(groups) if a==y and b==x]) for y,x in product(order,clock)}
    assert all(len(val)==3 for val in ix.values())
    rev={('chr2' if k.startswith('Grin1') else 'chr11',str(x),str(y),'-'):k for k,(x,y) in introns.items()}
    select={}
    with read('RR') as f:
        next(f)
        for i,line in enumerate(f,1):
            if not line.startswith(('chr2\t','chr11\t')):continue
            c,a,b,_,s,*more=line.split('\t',6)
            if (c,a,b,s) in rev:select[str(i)]=rev[c,a,b,s]
    assert len(set(select.values()))==len(select) and 'Grin1_N1_skip' in select.values()
    counts={k:np.zeros(len(meta),dtype=int) for k in introns}
    with read('MM') as f:
        sizes=next(x for x in f if not x.startswith('%'))
        assert list(map(int,sizes.split()[:2]))==[i,len(meta)]
        for n,line in enumerate(f,1):
            row,_,rest=line.partition('\t')
            if row in select:
                j,k=map(int,rest.split())
                counts[select[row]][j-1]+=k
    assert n==int(sizes.split()[2]) and sum(counts['Grin1_N1_skip'])>0
    return groups,meta,ix,counts,select

def run(d,out):
    collect(d)
    groups,meta,ix,counts,select=load(d)
    write_table(out/'visual182_counts.tsv','class light GSM SRX SRR '+' '.join(counts),[(*g,*m,*(x[i] for x in counts.values())) for i,(g,m) in enumerate(zip(groups,meta))])
    write_table(out/'visual182_introns.tsv','label mm10_start mm10_end matrix_row total',[(k,a,b,next((r for r,l in select.items() if l==k),'absent'),sum(counts[k])) for k,(a,b) in introns.items()])
    stats=[]
    ch=list(channels(counts))
    ext=counts.copy()
    for k,j in (('right_short','extra_in'),('skip_short','extra_out')):
        ext['Grin1_C1_'+k]=counts['Grin1_C1_'+k]+counts['Grin1_'+j]
    ch.extend((a+'_extra',b,c,e) for a,b,c,e in channels(ext) if a=='C1')
    for feature,edge,inc,skip in ch:
        y=inc+skip
        for g in order:
            for t in (*clock,'all'):
                ids=ix[g,t] if t!='all' else np.concatenate([ix[g,c] for c in clock])
                ok=ids[y[ids]>0]
                f=100*inc[ok]/y[ok]
                v=[g,t,feature,edge,len(ids),len(ok),inc[ids].sum(),skip[ids].sum()]
                if len(f):
                    v.extend(round(z,5) for z in (100*inc[ids].sum()/y[ids].sum(),np.mean(f),min(f),max(f)))
                else:v+=['NA']*4
                stats.append(v)
    write_table(out/'visual182.tsv','group condition feature edge libraries valid inc skip pooled_pct available_mean_pct minimum maximum',stats)
if __name__=='__main__':run(*map(Path,sys.argv[1:3]))

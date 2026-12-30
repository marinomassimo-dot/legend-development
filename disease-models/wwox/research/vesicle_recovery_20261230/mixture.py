"""Mixture feasibility. See mixture_plan.md for definitions. RNA quantities only."""
from pathlib import Path
import numpy as np,csv,sys,re,gzip,collections,itertools,hashlib
from compare_guides import writer
groups={
'neuron':'RBFOX3 MAP2 ELAVL3 TUBB3',
'synaptic':'SYN1 SYT1 SNAP25',
'glutamate':'SLC17A7 CAMK2A NEUROD6',
'inhibition':'GAD1 GAD2 SLC32A1',
'astrocyte':'ALDH1L1 GLUL AQP4 SLC1A3',
'progenitor':'SOX2 PAX6 NES',
'oligodendroglia':'OLIG2 SOX10 PLP1',
'microglia':'P2RY12 AIF1 CX3CR1',
'vascular':'CLDN5 PECAM1 KDR'}
want=set(' '.join(groups.values()).split())
def gm(a,axis=0):return np.exp(np.mean(np.log(a),axis=axis))
def ratio(x,k):return gm(x[k])/gm(x[~k])
def estimate(x,k):
    if min(x)<=0:return ['NA']*3
    r=[ratio(np.delete(x,j),np.delete(k,j)) for j in range(len(x))]
    return np.round([ratio(x,k),min(r),max(r)],6)
def measurements(d):
    tx={}
    for s in gzip.open(d/'Mus_musculus.GRCm38.cdna.all.fa.gz','rt'):
        if not s.startswith('>') or 'transcript_biotype:protein_coding ' not in s:continue
        v=re.search('gene_symbol:(\\S+)',s)
        if v and v[1].upper() in want:tx[s.split()[0][1:]]=v[1].upper()
    rows=list(csv.DictReader(open('a1_inputs.tsv'),delimiter='\t'))
    scale={r['id']:int(r['reads'])/1e6 for r in csv.DictReader(open('run_check.tsv'),delimiter='\t')}
    for g in ['GSE158681','GSE158682','GSE156243']:
        h=g=='GSE156243'
        path=next(d.glob(g+'*txt.gz'))
        assert hashlib.sha256(path.read_bytes()).hexdigest() in Path('geo.sha256').read_text()
        with gzip.open(path,'rt') as f:
            reader=csv.reader(f,delimiter='\t')
            start=1 if h else 3
            L=next(reader)[start:]
            D=collections.defaultdict(lambda:np.zeros(len(L)))
            SUM=np.zeros(len(L))
            for line in reader:
                vals=np.array(line[start:],float)
                SUM+=vals
                gen=line[0].upper() if h else tx.get(line[0])
                if gen in want:D[gen]+=vals
        for model in sorted({r['source'] for r in rows if r['source'].startswith(g if not h else 'organoid_Q20')}):
            for contrast in (['Cleft','Cright'] if h else ['C_vs_rest']):
                u=[r for r in rows if r['source']==model and r['contrast']==contrast]
                l=[j['library'] for j in u]
                pos=[L.index('c'+s.lower() if h else s) for s in l]
                markers={x:(D[x]*1e6/SUM if h else D[x])[pos] for x in want}
                t=np.array(['KO' in s for s in l])
                a,b=[np.array([float(r[k]) for r in u]) for k in ('first','second')]
                if h:
                    mult=np.array([scale['SRR1245354'+str(i)] for i in range(len(l))])
                    a,b=a/mult,b/mult
                yield model,contrast,l,t,markers,a,b
if __name__=='__main__':
    base=writer('mixture_units','source event markers library marker_value includes skips')
    w=writer('mixture','source event markers min_gene_ratio max_gene_ratio ratio low high')
    mix=writer('fixed_sources','source event n g feasible neuro_ratio other_ratio redistribution minimum_share maximum_share')
    for s,h,L,k,D,a,b in measurements(Path(sys.argv[1])):
        for z in sorted(want):
            for label,x,y,v in zip(L,D[z],a,b):base([s,h,z,label,x,y,v])
        P={}
        for tag,genes in groups.items():
            G=[D[z] for z in genes.split()]
            ratios=[ratio(x,k) for x in G if min(x)>0]
            if min(np.array(G).flat)<=0:
                w([s,h,tag,*['NA']*5])
                continue
            P[tag]=gm(G)
            w([s,h,tag,round(min(ratios),5),round(max(ratios),5),*estimate(P[tag],k)])
        for first in ['neuron','synaptic','inhibition','glutamate']:
            if first not in P:continue
            w([s,h,'C/'+first,'NA','NA',*estimate(a/P[first],k)])
            for second in ['astrocyte','oligodendroglia','progenitor','microglia','vascular']:
                if second not in P:continue
                w([s,h,first+'/'+second,'NA','NA',*estimate(P[first]/P[second],k)])
                w([s,h,'Cratio/('+first+'/'+second+')','NA','NA',*estimate((a/b)/(P[first]/P[second]),k)])
        p=a/(a+b)
        for n,g in itertools.product([.7,.8,.9,.95,.99,1],[0,.05,.1,.2]):
            f=(p-g)/(n-g)
            ok=(f.min()>0 and f.max()<1)
            M=[ratio((a+b)*v,k) for v in [f,1-f]] if ok else []
            mix([s,h,n,g,int(ok),*(list(np.round([*M,M[0]/M[1]],6)) if ok else ['NA']*3),round(min(f),5),round(max(f),5)])

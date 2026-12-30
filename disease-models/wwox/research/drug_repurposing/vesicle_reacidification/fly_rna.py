"""Public Drosophila whole-head featureCounts. Compare within experiments and backgrounds."""
import sys,gzip,re,itertools
from collections import defaultdict
from common import *
panels=dict(V0='Vha100-1 Vha16-1 VhaAC39-1',V1='Vha68-2 Vha55 Vha44 Vha26 Vha13 VhaSFD',coat='Chc AP-2mu',uncoat='aux Hsc70-4',sv='nSyb Syt1 Csp Syn')
singles='Wwox Gad1 VGAT VGlut EndoA Synj Hsc70Cb Rab3 elav'.split()
genes=sorted(set(' '.join(panels.values()).split()+singles))
def matrix(base):
    files=[];cells=[];ids={};biotype={}
    def add(f):
        files.append([str(f.relative_to(base)),digest(f)]);return f
    with gzip.open(add(base/'Drosophila_melanogaster.BDGP6.32.105.gtf.gz'),'rt') as s:
        for line in s:
            if '\tgene\t' not in line:continue
            a=dict(re.findall('([a-z_]+) "([^"]+)"',line))
            g=a['gene_id'];ids[g]=a.get('gene_name',g);biotype[g]=a['gene_biotype']
    for k in genes:assert list(ids.values()).count(k)==1,k
    units=[];outputs=[];data={};gene_order=None
    for series,project in [('E-MTAB-14948','PRJEB87283'),('E-MTAB-14949','PRJEB87284')]:
        table=lambda path:list(csv.DictReader(add(path).open(),delimiter='\t'))
        ena={r['run_accession']:r for r in table(base/(project+'.tsv'))}
        g=defaultdict(list)
        for t in table(base/'fly'/(series+'.sdrf.txt')):g[t['Derived Array Data File']].append(t)
        assert len(g)==len(ena)
        names=[];x=[]
        for file in sorted(g):
            a,b=g[file]
            assert all(a[t]==b[t] for t in ('Source Name','Comment[ENA_RUN]','Characteristics[genotype]','Comment[BioSD_SAMPLE]'))
            name=a['Source Name'];run=a['Comment[ENA_RUN]']
            assert ena[run]['sample_title']==name and ena[run]['sample_accession']==a['Comment[BioSD_SAMPLE]']
            assert a['Characteristics[age]']=='14' and a['Characteristics[sex]']=='female' and a['Characteristics[organism part]']=='head'
            short=name.split('_')[0]
            assert file.startswith(short+'_')
            assert (short[0] in 'FHJL')==('Wwox' in a['Characteristics[genotype]'])
            assert (short[0] in 'FGJK')==name.endswith('LacZ')
            with add(base/'fly'/file).open() as f:
                next(f);next(f)
                rows=[(line.split('\t',1)[0],int(line.rsplit('\t',1)[-1])) for line in f]
            order,counts=zip(*rows)
            if gene_order is None:gene_order=order
            assert gene_order==order
            names.append((short,run));x.append(counts)
        x=np.array(x,float).T
        keep=(x.min(1)>0)&np.array([biotype.get(k)=='protein_coding' for k in order])
        norm=np.median(x[keep]/np.exp(np.log(x[keep]).mean(1,keepdims=True)),axis=0)
        norm*=np.median(x.sum(0)/norm)
        ind={ids[k]:j for j,k in enumerate(order) if ids.get(k) in genes}
        for j,(n,r) in enumerate(names):
            spec={k:x[ind[k],j] for k in genes}
            units.append([series,n,r,int(x[:,j].sum()),norm[j],*map(int,spec.values())])
            spec.update({k:sum(spec[i] for i in v.split()) for k,v in panels.items()})
            spec.update(dict(size=norm[j],all=x[:,j].sum()))
            data[n]=spec
    save('fly_units.tsv','series unit run assigned size '+' '.join(genes),units)
    save('fly_inputs.tsv','path sha256',files)
    return data
def contrast(data):
    out=[]
    comparisons=[(k,'size') for k in genes+list(panels)]+[(k,'all') for k in ('Wwox','VGAT','V0','V1')]+[tuple(k.split('/')) for k in 'V0/V1 Vha100-1/Vha55 Vha100-1/sv uncoat/coat aux/coat aux/sv Synj/coat VGAT/sv VGAT/Gad1 VGlut/sv'.split()]
    for a,b,mode,bg in [('F','G','KD','LacZ'),('H','I','KD','Abeta'),('J','K','gain','LacZ'),('L','M','gain','Abeta')]:
        arms=[[s for s in data if s.startswith(k)] for k in (a,b)]
        assert list(map(len,arms))==[4,3 if a=='L' else 4]
        n=len(arms[0])
        idx=np.array(list(itertools.combinations(range(sum(map(len,arms))),n)))
        for u,v in comparisons:
            z=np.array([data[i][u]/data[i][v] for i in sum(arms,[])])
            assert z.ndim==1
            if not np.all(z>0):continue
            y=np.log2(z)
            perms=(len(y)*y[idx].mean(1)-y.sum())/(len(y)-n)
            t=perms[0]
            loo=[(np.delete(y[:n],k).mean() if k<n else y[:n].mean())-(y[n:].mean() if k<n else np.delete(y[n:],k-n).mean()) for k in range(len(y))]
            out.append([mode,bg,u,v,n,len(y)-n,2**t,2**min(loo),2**max(loo),len(perms),int((abs(perms)>=abs(t)-1e-10).sum())])
    save('fly_effects.tsv','perturbation background numerator denominator n_test n_reference fold omit_min omit_max allocations as_extreme',out)
if __name__=='__main__':contrast(matrix(Path(sys.argv[1])))

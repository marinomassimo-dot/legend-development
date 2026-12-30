"""Summarize within-exon hits by library, quality and transcript segment."""
import csv,collections
from splice import Path,sys,np,fc,tab,pairs,primary
def run(d,out):
    info=list(sorted(csv.DictReader(Path(__file__).with_name('PRJNA657175.tsv').open(),delimiter='\t'),key=lambda r:r['run_accession']))
    sizes=np.array([int(t['read_count']) for t in info])
    r=[];summary=[];values=[];comparison=[]
    counts=collections.Counter(s.split()[0] for s in (d/'region_tags.tsv').read_text().splitlines())
    for z in info:
        acc=z['run_accession']
        a={u[0]:u[1:] for u in csv.reader((d/(acc+'.regions.counts')).open(),delimiter='\t')}
        assert a['TOTAL'][:2]==[z['read_count'],z['base_count']]
        seen=sum(int(v[0]) for g,v in a.items() if ':' in g)
        hits=sum(int(v[0]) for g,v in a.items() if ':' not in g and g!='TOTAL')
        summary.append([acc,a['TOTAL'][2],hits,seen-hits])
        r.append(a)
    for method in ('exact','Q20','reverse'):
        table={}
        for g in sorted(counts):
            x=np.array([list(map(int,t[g])) for t in r])
            v={'exact':x[:,0],'Q20':x[:,1],'reverse':x[:,0]-x[:,2]}[method]
            labels=g.split(':')
            table[g]=v
            values.append([method,*labels,counts[g],*v,int(min(v)>=20),*fc(v*1e6/sizes)])
        for part in ('leader','body','tail'):
            for g,h in pairs+[(g,'SYN1+SNAP25+SYT1') for g in primary]:
                tags=[t+':'+part for t in [g]+h.split('+')]
                if any(t not in table for t in tags):continue
                t=np.stack([table[k] for k in tags])
                score=fc(t[0]/np.exp(np.log(t[1:]).mean(0))) if np.min(t)>0 else ['NA']*3
                comparison.append([method,part,g,h,t.min(),int(t.min()>=20),*score])
    tab(out/'regions_qc.tsv','library mixed_gene unique_reads excess_part_assignments',summary)
    tab(out/'within_exons.tsv','method gene part words C1 C2 K1 K2 K3 K4 enough fold low high',values)
    tab(out/'within_ratios.tsv','method part numerator denominator minimum enough fold low high',comparison)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))

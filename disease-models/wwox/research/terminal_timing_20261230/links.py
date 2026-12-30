"""Public comparison keys. Coordinates mm10, inclusive exon edges, low-to-high order."""
from pathlib import Path
import collections,csv,sys
from geometry import save
from acquire import chosen
base=Path(__file__).parent
def read(p):
 with open(p)as f:return list(csv.DictReader(f,delimiter='\t'))
edges={
 'Atp2b2':{'enter':'113755388:113756832','inner':'113751690:113755217','leave':'113748848:113751564','skip':'113748848:113756832','short_exit':'113748848:113755217','short_entry':'113751690:113756832','up':'113757014:113758919'},
 'Atp6v0a1':{'enter':'101048525:101049459','leave':'101049476:101055026','skip':'101048525:101055026','alt_enter':'101048525:101054831','alt_leave':'101054848:101055026','other':'101048525:101049006','up':'101044623:101048418'},
 'Nptn':{'enter':'58582526:58618663','leave':'58619010:58623687','skip':'58582526:58623687','alt1':'58582526:58627834','alt2':'58582526:58640669'}
}
def sites(d):
 a={}
 for f in ['tags','accepted']:
    a[f]=collections.Counter(l.split()[0] for l in (d/(f+'.tsv')).read_text().splitlines())
 z=[]
 for name,m in edges.items():
    for k,i in m.items():
        labels=[h for h in a['tags'] if h.startswith(name+':') and ':'+i+':' in h]
        assert len(labels)==1
        h=labels[0];z.append([name,k,h,a['tags'][h],a['accepted'][h]])
 print('available sites',len(a['accepted']),len(a['tags']))
 print('anchor windows',sum(a['accepted'].values()),sum(a['tags'].values()))
 return z
def samples():
 geo={a['srx']:a for a in read(base/'geo.tsv')}
 runs={}
 for f in ['primary','repeat']:
    for a in chosen(f):
        k=a['experiment_accession']
        assert a['sample_title']==geo[k]['sample']==geo[k]['ENA_names']
        assert geo[k]['run_n']=='2'
        runs[k,f]=a
 z=[]
 for k,a in sorted(geo.items()):
    x,y=runs[k,'primary'],runs[k,'repeat']
    z.append([a['gsm'],k,'WT' if 'WT/WT' in a['sample'] else 'P47T',a['sample'].split('_')[-1][0],x['run_accession'],y['run_accession'],int(x['read_count']),int(y['read_count'])])
 assert len(z)==10 and len(set(t[i] for t in z for i in [4,5]))==20
 return z
if __name__=='__main__':
 d,o=map(Path,sys.argv[1:])
 save(o/'edges.tsv','gene role label designed passed',sites(d))
 z=samples()
 save(o/'mapping.tsv','gsm srx label sex_label first second reads1 reads2',z)
 print('read totals',sum(i[6]for i in z),sum(i[7]for i in z))

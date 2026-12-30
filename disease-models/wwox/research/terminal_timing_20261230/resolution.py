"""Enumerate target-containing read starts in ideal transcripts using only accepted tags.
Coordinates are 1-based inclusive exons. No inference about in vivo translation.
"""
from pathlib import Path
import collections,sys,gzip
from links import edges,sites,read,save
from reference import prefix
from postnatal import events,suffix
edges.update({
 'Gabrg2':{'enter':'41913993:41916284','skip':'41912591:41916284','leave':'41912591:41913970'},
 'Snap25':{'enter':'136763621:136770057','skip':'136763621:136769743','leave':'136770174:136773895','alt_leave':'136769860:136773895'}
})
def signatures(d,o):
 z=sites(d)
 save(o/'panel.tsv','gene role label designed passed',z)
 labels={k:(g,r)for g,r,k,_,_ in z}
 tags={s:labels[k] for k,s in (l.split() for l in open(d/'accepted.tsv'))if k in labels}
 ref={x['transcript']:x for x in read(d/'inventory.tsv')if x['gene'] in events}
 seq={}
 for nm in ['cdna.all','ncrna']:
    with gzip.open(d/(prefix+nm+'.fa.gz'),'rt') as f:
        for l in f:
            if l.startswith('>'):
                k=l[1:].split()[0]
                if k in ref:seq[k]=''
            elif k in ref:seq[k]+=l.strip().upper()
 assert len(seq)==len(ref)
 h='ENSMUST00000152831.7'
 index=[int(l.split('-')[1])-int(l.split('-')[0])+1 for l in ref[h]['exons'].split(',')]
 start=sum(index[:-3])
 for kind,i,j in [('only172',start+172,start+299),('only127',start,start+172)]:
    seq[kind]=seq[h][:i]+seq[h][j:]
    ref[kind]={'gene':'Atp2b2','type':'proposed_local_path'}
 rows=[]
 for t,s in seq.items():
    g=ref[t]['gene'];kind=ref[t]['type']
    arm='other'
    if t.startswith('ENSMUST'):
        for aa,l in zip(('incl','ref'),events[g]):
            if suffix(t)in l:arm=aa
    found=collections.defaultdict(list)
    for i in range(len(s)-30):
        k=tags.get(s[i:i+31])
        if k:
            assert k[0]==g
            found[k[1]].append(i)
    for L in (75,101):
        tally={r:{j for i in starts for j in range(max(0,i+31-L),min(i,len(s)-L)+1)} for r,starts in found.items()}
        for r,v in tally.items():
            shared={a:len(v&b) for a,b in tally.items()if a!=r and v&b}
            rows.append([g,t,kind,arm,L,r,len(v),','.join(a+'='+str(n) for a,n in sorted(shared.items())) or '-'])
 save(o/'resolution.tsv','gene transcript biotype arm length junction starts shared',sorted(rows))
 assert all(n<=L-19 for g,t,b,a,L,r,n,c in rows)
if __name__=='__main__':signatures(*map(Path,sys.argv[1:]))

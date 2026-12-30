"""Reconcile every original and alternative inclusion/skip count using within-read overlap."""
from pathlib import Path
from compare_guides import writer,csv,np
from read_analysis import ids,tots
import hashlib,sys,itertools
d=Path(sys.argv[1])
sums=[]
for pos,acc in enumerate(ids):
    path=d/(acc+'.offsets.counts')
    sums.append(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.name+'\n')
    assert path.read_text().splitlines()[0].split()[1]==str(tots[pos])
p=Path('offset.sha256')
if p.exists():assert ''.join(sums)==p.read_text()
else:p.write_text(''.join(sums))
left=(1<<9)-1
right=left<<12
skip=((1<<12)-1)<<24
center=1<<36
center0=1<<30
T={(r['screen'],r['junction'].split(':')[2],r['junction'].split(':')[3]):[int(r[q]) for q in ids] for r in csv.DictReader(open('reads_sites.tsv'),delimiter='\t') if r['junction'].startswith('ATP6V0A1:17:425')}
U={r['source']:[[int(v) for v in r[q].split(',')] for q in ['include','skip']] for r in csv.DictReader(open('hs_counts.tsv'),delimiter='\t') if r['event'].startswith('ATP6V0A1:17:425')}
weights=writer('geometry','screen library left right both union center center_only wide_only skip central_skip extra_skip')
summary=writer('geometry_summary','screen include skip wt ko pp omit_min omit_max')
tiling=writer('tiling','screen left_or_right include_index skip_index wt ko pp min_coverage')
aligned=writer('aligned','screen edge upstream_bases inclusion skip wt ko pp omit_min omit_max min_coverage')
for mode,tag in enumerate(['all','Q20']):
    M=[]
    for j,k in enumerate(ids):
        x=[list(map(int,t.split())) for t in (d/(k+'.offsets.counts')).read_text().splitlines()[1:]]
        assert not any(u&(left|right|center) and u&skip for u,_,v in x)
        def n(hit,absent=0,also=None):
            return sum(r[2] for r in x if r[mode]&hit and not r[mode]&absent and (also is None or r[mode]&also))
        a,b,c,e,f,g,h=[n(v) for v in [left,right,left|right,center,skip,center0,left|right|center]]
        assert [a,b,f]==[T[tag,str(l),str(r)][j] for l,r in [(42507627,42508572),(42508589,42513861),(42507627,42513861)]]
        assert [e,g]==[v[j] for v in U[tag]]
        ab=n(left,also=right)
        weights([tag,k,a,b,ab,c,e,n(center,left|right),n(left|right,center),f,g,f-g])
        z={'left':a,'right':b,'either':c,'both':ab,'center':e,'any':h,'wide_skip':f,'central_skip':g}
        z.update({i:n(1<<i) for i in range(36)})
        z.update({'L_skip':n(((1<<9)-1)<<24),'R_skip':n(((1<<9)-1)<<27)})
        M.append(z)
    def score(i,s):
        u=np.array([v[i] for v in M],float)
        n=u+np.array([v[s] for v in M],float)
        assert np.all(n>0)
        a=u/n
        omit=[np.delete(a[2:],j-2).mean()-a[:2].mean() if j>=2 else a[2:].mean()-a[1-j] for j in range(6)]
        return [*np.round([a[:2].mean(),a[2:].mean(),(a[2:].mean()-a[:2].mean())*100,100*min(omit),100*max(omit)],5),int(min(n))]
    for i,s in itertools.product(['left','right','both','either','center','any'],['wide_skip','central_skip']):
        summary([tag,i,s,*score(i,s)[:-1]])
    for offset,label in [(0,'left'),(12,'right')]:
        for i,s in itertools.product(range(offset,offset+9),range(24,36)):
            f=score(i,s)
            tiling([tag,label,i,s,*f[:3],f[-1]])

    for label,up,offset in [('left',21,21),('right',18,30)]:
        for k in range(up,up-9,-1):
            aligned([tag,label,k,offset-k,45-k,*score(offset-k,45-k)])
        q='L_skip' if label=='left' else 'R_skip'
        aligned([tag,label,'union',label,q,*score(label,q)])

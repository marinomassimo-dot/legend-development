"""Prespecified GSS read contrast with positioning controls and exploratory full-read results."""
from annotation import *
import statistics as st,itertools,json,math
runs={r['run_accession']:r for r in csv.DictReader(open('runs.tsv'),delimiter='\t')}
ids=sorted(runs)
assert ['KO/WWOX' in runs[k]['experiment_title'] for k in ids]==[False]*2+[True]*4
def stats(v):
    a,b=v[:2],v[2:]
    ar=st.mean(b)/st.mean(a) if sum(a) else None
    if min(v)<=0:return [ar,None,None,None,None]
    def change(a,b):return st.geometric_mean(b)/st.geometric_mean(a)
    g=change(a,b)
    loo=[change(a[:i]+a[i+1:],b) for i in range(2)]+[change(a,b[:i]+b[i+1:]) for i in range(4)]
    pairs=list(itertools.combinations(range(6),2))
    dev=[abs(math.log2(change([v[i] for i in c],[v[i] for i in range(6) if i not in c]))) for c in pairs]
    return [ar,g,min(loo),max(loo),sum(d>=dev[0]-1e-8 for d in dev)/15]
def rounding(v):return [round(x,6) if isinstance(x,float) else x for x in v]
def tsv(fn):return list(csv.DictReader(open(fn+'.tsv'),delimiter='\t'))
files=[]
for k in ids:
    r=json.loads((base/(k+'.checked.json')).read_text())
    assert r['reads']==int(runs[k]['read_count'])
    files.append([r[a] for a in ('id','url','sha256','sra_bytes','reads','panel','subset')])
table('sra_manifest.tsv','id source sha256 bytes reads retained retained_hash',files)
data={k:tsv(k) for k in ids}
samp=[];results=[];controls=[];percentiles=[]
specific=defaultdict(list)
for r in tsv('specificity'):specific[r['id'],int(r['width'])].append(int(r['specific']))
def add(w,field,region,vals):
    results.append(rounding([w,field,region,*vals,*stats(vals)]))
def rpm(v):return [a*1e6/int(runs[k]['read_count']) for k,a in zip(ids,v)]
def div(a,b):return [x/y for x,y in zip(a,b)]
for w,field in itertools.product((14,18,10),('count','q20','distinct_offsets')):
    M={k:{r['id']:int(r[field]) for r in data[k] if int(r['width'])==w} for k in ids}
    def vec(name):return [M[k][name] for k in ids]
    def internal(g):
        return [st.mean(M[k][g+'.j'+str(i)] for i in range(4,11)) for k in ids]
    names=['GSS.j1','GSS-217.j1','GSS-228.j1']
    first=[sum(M[k][j] for j in names) for k in ids]
    mid=internal('GSS')
    assert all(all(specific[a,w]) for a in names+['GSS.j'+str(i) for i in range(4,11)])
    for i,k in enumerate(ids):
        samp.append(rounding([k,w,field,*[M[k][a] for a in names],first[i],mid[i],first[i]/mid[i],M[k]['GSS.j12'],M[k]['GSS-203.j12']]))
    add(w,field,'start/internal',div(first,mid))
    if field!='distinct_offsets':
        add(w,field,'start_RPM',rpm(first))
        add(w,field,'internal_RPM',rpm(mid))
    for a in names+['GSS.j2','GSS.j12','GSS-203.j12']+['GSS.aa'+str(i) for i in (8,24,42,45,65,215,340,434,455,470)]:
        add(w,field,a+'/internal',div(vec(a),mid))
    if field=='distinct_offsets':continue
    nums=[]
    for g in sorted(set(Path('panel.txt').read_text().splitlines()[1].split())):
        targets=[g+'.j'+str(i) for i in (1,4,5,6,7,8,9,10)]
        if not all(j in M[ids[0]] and all(specific[j,w]) for j in targets):continue
        xx=vec(g+'.j1'); yy=internal(g)
        if min(yy)<=0:continue
        res=stats(div(xx,yy))
        adequate=min(xx)>=5 and min(yy)>=5
        controls.append(rounding([w,field,g,min(xx),min(yy),adequate,*res]))
        if adequate:nums.append(res[1])
    effect=stats(div(first,mid))[1]
    if nums and effect:
        percentiles.append(rounding([w,field,len(nums),effect,sum(g<=effect for g in nums),st.median(nums),effect/st.median(nums),min(nums),max(nums)]))
table('gss_per_library.tsv','run width filter first205 first217 first228_class first_sum internal_mean ratio end_canonical end203',samp)
head=' arithmetic geometric leave_min leave_max p_labels'
table('gss_comparison.tsv','width filter feature '+' '.join(ids)+head,results)
table('anchor_controls.tsv','width filter gene min_first min_internal adequate'+head,controls)
table('anchor_position.tsv','width filter eligible target lower_equal median normalized smallest largest',percentiles)
r=defaultdict(dict)
for row in tsv('complete_reads'):
    r[(row['gene'],row['region'])][row['run']]=int(row['specific'])
outs=[]
for (gene,region),d in sorted(r.items()):
    a=[d[k] for k in ids]
    outs.append(rounding([gene,region,*a,*stats(rpm(a))]))
table('read_effects.tsv','gene region '+' '.join(ids)+head,outs)

"""Simultaneous stimulus support, within one pair and one postsynaptic clamp."""
import csv,collections,itertools
from choices import rows
from ordinals import save
def main():
    data=list(rows('interleaved.tsv'))
    summary=[];detail=[]
    for cls in ('ex','in'):
        for f in ('all','single','good','strict'):
            cells=collections.defaultdict(list)
            for x in data:
                if x['cls']!=cls or x['mode']=='na' or f!='all'and x[f]!='1':continue
                key=tuple(x[k] for k in ('slice','target','pair','mode','gap'))
                if float(key[-1])==0:continue
                cells[key].append(x)
            for label in ('other','own','own_one','converging','pre_own','pre_other'):
                for gap in sorted({k[-1] for k in cells},key=float):
                    s=collections.Counter();slices=set();ts=set();used=set()
                    for k,L in cells.items():
                        if k[-1]!=gap:continue
                        a=[r for r in L if int(r[label])>0];b=[r for r in L if not int(r[label])]
                        s['units']+=1;s['pos']+=len(a);s['neg']+=len(b)
                        if not (a and b):continue
                        s['overlap']+=1
                        pairs=list(itertools.product(a,b))
                        s['pairs']+=len(pairs)
                        near=[(r,t)for r,t in pairs if abs(float(r['actual'])-float(t['actual']))<=1]
                        prox=[(r,t)for r,t in near if abs(float(r['elapsed'])-float(t['elapsed']))<=60]
                        if near:s['near']+=1
                        if prox:s['time']+=1
                        slices.add(k[0]);ts.add(k[1])
                        used.update((k[0],x['rec'])for x in L)
                        detail.append([cls,f,label,*k,len(a),len(b),len(pairs),len(near),len(prox)])
                    summary.append([cls,f,label,gap,*[s[k]for k in 'units pos neg overlap pairs near time'.split()],len(slices),len(ts),len(used)])
    save('iso_support.tsv','recipient rule command gap pair_modes yes no mixed_modes possible_pairs within_ms_modes within_minute_modes mixed_slices mixed_targets distinct_acquisitions',summary)
    save('iso_detail.tsv','recipient rule command slice target pair mode gap yes no pairs within_ms within_minute',detail)
    D=[r for r in rows('interleaved.tsv')if r['strict']=='1'and float(r['gap'])>0]
    quiet=[]
    for k in ('ex','in'):
        for a in ('own','other'):
            for tag in ('1000','2000','4000'):
                def sel(g):
                    return {(r['slice'],r['target'],r['pair'],r['mode'])for r in D if r['cls']==k and r[a]=='0'and r['gap']in g}
                x=sel({'125','250'})&sel({tag})
                quiet.append([k,a,tag,len(x),len({i[0]for i in x})])
    save('iso_quiet.tsv','recipient no_command long_ms modes slices',quiet)
if __name__=='__main__':main()

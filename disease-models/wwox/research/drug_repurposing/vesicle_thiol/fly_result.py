"""Aggregate indistinguishable fly Gss paralogs using only verified first ends of pairs."""
from tools_vt import *
import numpy as np
from itertools import combinations
from fly_fetch import keys
def summarize(d,s,letters):
    assert letters in ('FG','HI','JK')
    exp=load('fly_head_units.tsv','unit')
    out=[];units=[];markers=[]
    filt='reads Q20 five_words twenty_words'.split()
    controls=load('fly_head_changes.tsv','experiment background denominator feature')
    bg='LacZ' if letters!='HI' else 'AB42'
    rows={}
    for n,acc,url,size,md,rn in keys(d,letters):
        hit=s/(n+'.hits')
        ok=(s/(n+'.ok')).read_text().split()
        assert ok[:6]==[n,acc,str(size),md,sha(s/'valid'),sha(hit)] and int(ok[6]) in [rn,rn//2]
        q=exp[n,]
        assert q['run']==acc
        markers.append(ok)
        h=load(hit,'feature')
        for (f,),r in h.items():units.append([n,acc,f,*[r[c]for c in filt],r['forward'],r['starts']])
        rows[n]=(int(ok[6]),q,h)
    order=sorted(rows.keys())
    data=[rows[n]for n in order]
    assert len(data)==8 and order[3].startswith(letters[0]) and order[4].startswith(letters[1])
    index=np.array(list(combinations(range(8),4)))
    head={k.upper():k for k in data[0][1]}
    for c in filt:
        def cnt(g):return np.array([int(h[g,][c])for _,_,h in data])
        ref={'size':np.array([float(q['size'])for _,q,_ in data]),'raw_depth':np.array([k for k,_,_ in data]),
             'synaptic':sum(cnt(g) for g in 'NSYB SYT1 CSP SYN'.split())}
        for f, in data[0][2]:
            if min(cnt(f))<=0:continue
            for name,den in ref.items():
                x=cnt(f);v=np.log2(x/den)
                deltas=2*v[index].mean(1)-2*v.mean()
                assert np.isclose(deltas[0],v[:4].mean()-v[4:].mean())
                om=[(np.delete(v[:4],i).mean()if i<4 else v[:4].mean())-(np.delete(v[4:],i-4).mean()if i>=4 else v[4:].mean()) for i in range(8)]
                old=controls.get(('gain' if letters=='JK' else 'KD',bg,'size',head.get(f,'')),{}).get('fold') if name=='size' else None
                out.append([f,bg,c,name,sum(x[:4]),sum(x[4:]),2**deltas[0],2**min(om),2**max(om),len(deltas),int(sum(abs(deltas)>=abs(deltas[0])-1e-10)),old])
    write('family_input_'+letters,'unit run bytes md5 key_sha256 hit_sha256 r1 bases mixed',markers)
    write('family_units_'+letters,'unit run feature '+' '.join(filt)+' forward starts',units)
    write('family_result_'+letters,'feature background filter denominator total_test total_reference ratio omit_min omit_max assignments extreme old_size_ratio',out)
if __name__=='__main__':summarize(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3])

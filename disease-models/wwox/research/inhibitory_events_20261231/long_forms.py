"""Normal mouse hippocampus, selected corrected long-read alignment structures."""
import gzip,sys,hashlib,collections
from choices import rows
from ordinals import save
from pathlib import Path
forms=['A','B','J']
labels=['P'+a+'_SC_M'+m+'_HIPP' for a,ms in [('14','56'),('21','15'),('28','12'),('56','12')] for m in ms]
def read(raw):
    for line in raw.splitlines():
        t=line.split(b'\t')
        if not t:continue
        assert t[0]==b'chr17' and t[5]==b'+'
        seq=[(int(t[1])+int(u)+1,int(t[1])+int(u)+int(k)) for u,k in zip(t[11].strip(b',').split(b','),t[10].strip(b',').split(b','))]
        assert seq[-1][1]==int(t[2]) and len(seq)==int(t[9])
        yield seq
def path(q):
    return [(u[1],v[0]) for u,v in zip(q,q[1:])]
def test(q,s):
    for i,(l,r)in enumerate(q):
        if not l<=s[0][0]<=r:continue
        p=q[i:i+len(s)]
        return len(p)==len(s) and path(p)==path(s) and p[-1][1]>=s[-1][1]
    return False
def code():
    a={}
    for r in rows('GB_paths.tsv'):
        if r['ref']!='GRCm38.92':continue
        k={2880:'A',2532:'B',687:'J'}.get(int(r['cds_nt']))
        if k:
            w=[tuple(map(int,t.split('-')))for t in r['coding_path'].split(',')]
            if k in a:assert a[k]==w
            a[k]=w
    return a
def main(d):
    cds=code()
    audit=[];events=[]
    for label in labels:
        p=d/(label+'_Gabbr1.bed.gz')
        a=p.with_suffix('.audit').read_text().split()
        raw=gzip.open(p,'rb').read()
        assert a[-1]==hashlib.sha256(raw).hexdigest() and len(raw.splitlines())==int(a[-2])
        audit.append(a)
        counts=collections.Counter()
        for q in read(raw):
            j=path(q)
            # Entry to shared block requires physical support on both sides.
            j0=(37047657,37048421)in j
            if j0:
                counts['common']+=1
                counts['to_A']+=int((37048606,37049777)in j)
                counts['to_J']+=int(any(l==37048421 and r>=37048824 for l,r in q))
            for k,c in cds.items():
                if test(q,c):
                    counts[k]+=1
                    end={'J':37049467,'A':37075067,'B':37074304}[k]
                    counts[k+'_near']+=int(abs(q[-1][1]-end)<=50)
                    counts[k+'_wide']+=int(abs(q[-1][1]-end)<=250)
                    counts[k+'_alt']+=int(q[0][0]<=37046289 and (37046289,37046695)in j)
                    counts[k+'_start1']+=int(q[0][0]<=37046289 and (37046289,37046695)in j and abs(q[-1][1]-end)<=50)
                    counts[k+'_start2']+=int(37046289<q[0][0]<=37046695 and abs(q[-1][1]-end)<=50)
            counts['common_B']+=int((37051159,37054131)in j)
        keys=['common','to_A','to_J','common_B']+[k+z for k in forms for z in ('','_near','_wide','_alt','_start1','_start2')]
        events.append([label,*[counts[k]for k in keys]])
    save('GB_bed.tsv','label gene file_bytes low high range_sha256 local_reversals largest_backstep rows records_sha256',audit)
    save('GB_forms.tsv','label '+' '.join(keys),events)
if __name__=='__main__':main(Path(sys.argv[1]))

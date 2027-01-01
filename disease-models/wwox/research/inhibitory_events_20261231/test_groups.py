"""Known-string unit test of 10-base offset, strand reversal, quality and 86-base boundaries."""
import subprocess,gzip
from collections import Counter
from link41 import rc
def test(d):
    file=d/'accepted.tsv'
    tags=dict(x.split() for x in file.read_text().splitlines())
    pattern=[];records=[]
    for arm in ['A','C']:
        words=[tags['GABBR1:splice'+k]for k in [arm+'out',arm,'AC']]
        assert words[0][10:]==words[1][:31] and words[1][10:]==words[2][:31]
        all3=words[0]+words[1][-10:]+words[2][-10:]
        for j in [-20,-10,-1,0,9,10,25,26,35,36,45]:
            for forward in (True,False):
                seq=('N'*max(0,j)+all3[max(0,-j):]+'N'*86)[:86]
                qual='I'*44+'!'+'I'*41
                if not forward:seq=rc(seq);qual=qual[::-1]
                records.append('@test\n'+seq+'\n+\n'+qual+'\n')
                label=[]
                for name,p in zip([arm+'out',arm,'AC'],[j,j+10,j+20]):
                    if 0<=p<=45:label.append(('splice'+name,p,(1 if forward else 4)+(0 if p<=44<p+41 else 2)))
                pattern.append(tuple(sorted(label)))
    p=subprocess.run([d/'scan','scan',file,'/dev/stdin'],input=gzip.compress(''.join(records).encode()),capture_output=True,check=True)
    observed=Counter()
    for row in p.stdout.decode().splitlines():
        if not row.startswith('GROUP'):continue
        _,u,n=row.split()
        observed[tuple(sorted((k,int(a),int(b)) for k,a,b in (v.split(':')for v in u.split(','))))]+=int(n)
    assert Counter(pattern)==observed
    print(len(records),'known offsets, exact overlaps, orientations and quality masks passed')


if __name__ == "__main__":
    from scanner_fixture import run_check
    run_check("linked_groups.cpp", test)

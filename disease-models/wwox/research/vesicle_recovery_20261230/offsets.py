"""Last positional check, reuses only genome/transcriptome-filtered paths. Exact tilings, no new reference targets."""
from readcheck import run,Path,subprocess,sys
def scan(d):
    subprocess.run(['g++','-O3','-std=c++17','a1_offsets.cpp','-lz','-o',d/'profile'],check=True)
    records=[u.split() for u in (d/'accepted.tsv').read_text().splitlines() if u.startswith('ATP6V0A1:17:425')]
    center={u.split()[0].split(':')[-1]:u.split()[1] for u in (d/'short.tsv').read_text().splitlines() if u.startswith('ATP6V0A1:17:425')}
    with (d/'offsets.tsv').open('w') as stream:
        added=set()
        for i,(l,r) in enumerate([(42507627,42508572),(42508589,42513861),(42507627,42513861)]):
            tags={v for key,v in records if key.startswith(f'ATP6V0A1:17:{l}:{r}:')}
            assert len(tags)==[9,9,12][i]
            # Order the overlapping 31-mers by their one-base forward displacement.
            starts=[t for t in tags if not any(other[1:]==t[:-1] for other in tags)]
            assert len(starts)==1
            prev=starts[0]
            for j in range(len(tags)):
                assert prev not in added
                added.add(prev)
                print(12*i+j,prev,sep='\t',file=stream)
                if center['out']==prev:print('skip center',12*i+j)
                if j+1<len(tags):
                    match=[u for u in tags if prev[1:]==u[:-1]]
                    assert len(match)==1
                    prev=match[0]
        assert center['out'] in added and center['in'] not in added
        print(36,center['in'],sep='\t',file=stream)
    tags={int(p):v for p,v in [u.split() for u in (d/'offsets.tsv').read_text().splitlines()]}
    for k in range(10,22):
        skip=tags[45-k]
        if k>=13:assert tags[21-k][:k]==skip[:k]
        if k<=18:assert tags[30-k][k:]==skip[k:]
    run(d,('offsets',),'profile')
if __name__=='__main__':scan(Path(sys.argv[1]).resolve())

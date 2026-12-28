"""Acquire public Sleep-EDF Expanded SC annotations, discarding EDF headers.
B Kemp et al., PhysioNet, doi:10.13026/C2X676, ODC Attribution 1.0.
"""
import concurrent.futures
import hashlib
from pathlib import Path
import sys
import urllib.request

ROOT = 'https://physionet.org/files/sleep-edfx/1.0.0/'
CHECK = '1bc88e19e2e921f7851d7cf61e31ceb8f6d670211ca546a323e9db5a77525edf'


def fetch(path):
    with urllib.request.urlopen(ROOT+path,timeout=45) as f:
        return f.read()


def files(cache):
    cache.mkdir(parents=True,exist_ok=True)
    master=cache/'sums'
    if not master.exists(): master.write_bytes(fetch("SHA256SUMS.txt"))
    assert hashlib.sha256(master.read_bytes()).hexdigest()==CHECK
    entries=[q.split() for q in master.read_text().splitlines() if q.endswith('Hypnogram.edf') and 'sleep-cassette/' in q]
    assert len(entries)==153
    return entries


def main(cache):
    def one(pair):
        digest, filename=pair
        p=cache/(digest+'.tal')
        if p.exists():return True
        for _ in range(2):
            try:
                d=fetch(filename)
                assert hashlib.sha256(d).hexdigest()==digest
                size=int(d[184:192])
                assert 256<size<len(d)
                p.write_bytes(d[size:])
                return True
            except (OSError,ValueError,AssertionError):
                continue
        return False
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        n=sum(pool.map(one,files(cache)))
    print('Verified before header removal',n,'/ 153')
    assert n==153


if __name__=='__main__':
    main(Path(sys.argv[1]))

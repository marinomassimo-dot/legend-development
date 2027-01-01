"""Optional targeted Allen r2.1 read. Reuse an existing full DB, or fetch only
the public pages containing selected IDs into a disposable sparse SQLite copy.
The latter requires explicit --ranges. No database or IDs are distributed.
"""
import bisect
import concurrent.futures
from pathlib import Path
import sqlite3
import tempfile
from urllib.request import Request, urlopen

SIZE = 11125997568
PAGE = 4096
URL = 'https://allen-synphys.s3-us-west-2.amazonaws.com/synphys_r2.1_medium.sqlite'
ETAG = '"d954cbad0d7c7b0002bf3a2879e40e90-1327"'


def read_block(pair):
    start,end = pair
    span = f'{PAGE*(start-1)}-{PAGE*end-1}'
    for attempt in range(3):
        try:
            req = Request(URL,headers={'Range': 'bytes='+span, 'If-Match':ETAG})
            with urlopen(req, timeout=20) as f:
                assert f.status == 206 and f.headers['Content-Range'] == 'bytes '+span+'/'+str(SIZE)
                assert f.headers['ETag'] == ETAG
                block = f.read()
                assert len(block) == PAGE*(end-start+1)
                return start,block
        except Exception:
            if attempt==2:
                raise


def interior(b, ids):
    # SQLite table b-tree interior cells have a left page and a rowid upper bound.
    assert b[0] == 5
    def number(i,n):
        return int.from_bytes(b[i:i+n],'big')
    def key(i):
        value = 0
        for c in b[i:i+8]:
            value = (value<<7) + (c&127)
            if c < 128:
                return value
        raise ValueError('unexpected rowid')
    offset = 0
    for j in range(number(3,2)):
        pos = number(12+2*j,2)
        stop = bisect.bisect_right(ids,key(pos+4),lo=offset)
        if stop > offset:
            yield number(pos,4), ids[offset:stop]
        offset = stop
    if offset < len(ids):
        yield number(8,4), ids[offset:]


def fetch(path, stim, response):
    active = {17:sorted(stim),24:sorted(response)}
    with path.open('w+b') as out, concurrent.futures.ThreadPoolExecutor(5) as pool:
        out.truncate(SIZE)
        _,header = read_block((1,256))
        out.write(header)
        while active:
            blocks = []
            for page in sorted(active):
                if page<=256:
                    continue
                if blocks and page - blocks[-1][1] <= 12 and page-blocks[-1][0]<128:
                    blocks[-1][1] = page
                else:
                    blocks.append([page,page])
            print('Pages, ranges',len(active),len(blocks),flush=True)
            for page,raw in pool.map(read_block,blocks):
                out.seek(PAGE*(page-1))
                out.write(raw)
            children = {}
            for page,ids in active.items():
                out.seek(PAGE*(page-1))
                b = out.read(PAGE)
                if b[0] == 13:
                    continue
                children.update(interior(b,ids))
            active = children


def retrieve(path, stim, response):
    with tempfile.TemporaryDirectory() as td:
        if path == '--ranges':
            path = Path(td)/'public.sqlite'
            fetch(path,stim,response)
        path = Path(path)
        assert path.stat().st_size == SIZE
        db = sqlite3.connect(path.resolve().as_uri()+'?mode=ro&immutable=1',uri=True)
        db.execute('pragma query_only=ON')
        db.execute('pragma trusted_schema=OFF')
        assert dict(db.execute("select name,rootpage from sqlite_master where name in ('stim_pulse','pulse_response')"))=={'stim_pulse':17,'pulse_response':24}
        def lookup(sql,ids):
            result = {k:db.execute(sql,(k,)).fetchone() for k in sorted(ids)}
            assert all(result.values())
            return result
        s=lookup('select recording_id,onset_time,duration from stim_pulse where id=?',stim)
        r=lookup('select pair_id,stim_pulse_id,in_qc_pass,meta from pulse_response where id=?',response)
        db.close()
        return s,r

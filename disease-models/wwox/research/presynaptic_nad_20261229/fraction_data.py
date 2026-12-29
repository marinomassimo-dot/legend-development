"""Read the processed PXD054879 tables. No vendor raw files. Requires inflate64."""
from pathlib import Path
import urllib.request as req, struct, time, io, zipfile, zlib, hashlib, sys

base='https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/08/PXD054879/'
def fetch(url,lo,hi):
    for attempt in range(3):
        try:
            request=req.Request(url,headers={'Range':f'bytes={lo}-{hi}'})
            with req.urlopen(request,timeout=85) as r:
                check=r.headers['Content-Range']
                assert check==f'bytes {lo}-{hi}/1329909845',check
                chunk=r.read(hi-lo+2)
                assert len(chunk)==hi-lo+1,len(chunk)
                return chunk
        except Exception:
            if attempt==2:raise
            time.sleep(2**attempt)
def stream(cache,name):
    import inflate64
    start=1329647701
    url=base+'PRIDE_diann-results.zip'
    meta=cache/'central.bin'
    if not meta.exists():meta.write_bytes(fetch(url,start,1329909844))
    entry=zipfile.ZipFile(io.BytesIO(meta.read_bytes())).getinfo('PRIDE_diann-results/report_'+name+'.tsv')
    assert entry.compress_type==9
    lo=entry.header_offset+start
    hdr=fetch(url,lo,lo+29)
    assert hdr[:4]==b'PK\x03\x04'
    lo+=30+sum(struct.unpack_from('<HH',hdr,26))
    dest=cache/(name+'.d64')
    n=dest.stat().st_size if dest.exists() else 0
    while n<entry.compress_size:
        count=min(8*1024*1024,entry.compress_size-n)
        b=fetch(url,lo+n,lo+n+count-1)
        with dest.open('ab') as out:out.write(b)
        n+=count
        print(name,n,entry.compress_size,flush=True,file=sys.stderr)
    assert n==entry.compress_size
    crc=0
    h=hashlib.sha256()
    size=0
    last=b''
    dec=inflate64.Inflater()
    with dest.open('rb') as f:
        for part in iter(lambda:f.read(65536),b''):
            block=dec.inflate(part)
            crc=zlib.crc32(block,crc)
            h.update(block)
            size+=len(block)
            lines=(last+block).split(b'\n')
            last=lines.pop()
            yield from lines
    if last:yield last
    assert (crc,size)==(entry.CRC,entry.file_size),(crc,size)
    print(name,size,crc,h.hexdigest(),file=sys.stderr)
if __name__=='__main__':
    for j,line in enumerate(stream(Path(sys.argv[1]),sys.argv[2])):
        if j<2:print(line.decode().strip(),flush=True)
    print(j)

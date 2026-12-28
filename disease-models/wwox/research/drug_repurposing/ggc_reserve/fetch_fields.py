"""Public UCSC processed study. Pass offline cached paths as extra arguments after destination."""
from pathlib import Path
import struct,zlib,json,sys,urllib.request as u
dest=Path(sys.argv[1])
dest.mkdir(exist_ok=True)
URL='https://cells.ucsc.edu/whole-brain-perturb/'
def get(f,route):
    if (dest/f).exists():return
    for where in sys.argv[2:]:
        p=Path(where)/f
        if p.is_file():
            (dest/f).symlink_to(p.resolve())
            return
    if route and route!='part':
        with u.urlopen(route,timeout=60) as a:(dest/f).write_bytes(a.read())
        return
    if route!='part':return
    g=f[5:-2]
    off,n=meta[g]
    for i in range(3):
        try:
            with u.urlopen(u.Request(URL+'exprMatrix.bin',headers={'Range':f'bytes={off}-{off+n-1}'}),timeout=65) as a:
                assert a.status==206 and a.getheader('Content-Range').startswith(f'bytes {off}-{off+n-1}/')
                b=a.read(n+1)
                assert len(b)==n
                v=zlib.decompress(b)
                assert v[2:2+struct.unpack('<H',v[:2])[0]].decode()==g
                (dest/f).write_bytes(b)
                print(g,n,flush=True)
                return
        except Exception as e:print(g,str(e),flush=True)
get('ucsc.json',URL+'dataset.json')
get('exprMatrix.json',URL+'exprMatrix.json')
get('mouse_s3.xlsx','https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx')
for k in 'source gene_target num_guides numRNAUMIs predicted_class predicted_subclass cell_type region_level2'.split():get(k+'.bin.gz',URL+'metaFields/'+k+'.bin.gz')
meta=json.loads((dest/'exprMatrix.json').read_text())
for g in 'Wwox Gclc Gclm Gss Gsr Slc1a1 Slc7a11 G6pdx Pgd Slc25a39 Slc25a40 Afg3l2 Slc25a3 Slc25a11 Cs Mdh2 Hspd1 Vdac1 Tomm40 Gpx1 Gpx4 Nfe2l2 Prdx6 Txnrd1 Nqo1 Srxn1 Chac1 Chac2 Ggct Oplah Ggt1 Ggt5 Ggt7'.split():
    if g in meta:get('gene_'+g+'.z','part')
    else:print(g,'not in index',flush=True)

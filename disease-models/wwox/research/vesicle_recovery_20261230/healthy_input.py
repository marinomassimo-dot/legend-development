"""Public UCSC processed HNOCA gene ranges and metadata only."""
from inputs import Path,sys,np,hashlib
import hnoca,json,time
names='DNM1 DNM2 DNM3 SH3GL1 SH3GL2 SYNJ1 HSPA8 DNAJC6 ATP6V0A1 ATP6V0A2 ATP6V0B ATP6V0D1 ATP6V0C ATP6V1A ATP6V1B2 ATP6V1H ATP6V1D ATP6V1E1 ATP6V1F ATP6V1G1 ATP6V1G2 SYP SYN1 VAMP2 SV2A GAD1 GAD2 SLC32A1 SLC38A1 SLC38A2 DCX SOX11 RBFOX3 SNAP25 SYT1 SLC12A5'.split()
def main(d):
    hnoca.obtain(d,True)
    ix=json.loads((d/'index.json').read_text())
    hashes=[]
    for g in names:
        tag=[a for a in ix if a.split('|')[-1]==g]
        assert len(tag)==1,(g,tag)
        for k in range(3):
            try:
                f=hnoca.get(d,g+'.bin',hnoca.root+'exprMatrix.bin',ix[tag[0]])
                break
            except (OSError,ValueError):
                if k==2:raise
                time.sleep(2**k)
        hashes.append(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+g+'.bin\n')
    path=Path(__file__).with_name('healthy.sha256')
    if path.exists():assert ''.join(hashes)==path.read_text()
    else:path.write_text(''.join(hashes))
if __name__=='__main__':main(Path(sys.argv[1]))

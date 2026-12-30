"""Audit the sample grouping information without emitting any barcode.
Download the two filtered barcode tables from GSE158684 supplementary files.
python3 barcodes255.py SOURCE_DIR OUT
"""
import sys,hashlib,gzip,re
from pathlib import Path
from ph242 import save
pins={'ctrl':'0b8947b9c2f75f72dea4036d19785fee12afb2e379fd104253aa6d64b8debc5c',
      'ko':'35b690f43e68ba38a7f3e8b97e8abcd25834192c85aada1762b1f82687061746'}
def main(src,out):
    info=[]
    for arm,pin in pins.items():
        b=(src/f'GSE158684_{arm}_filtered_barcodes.tsv.gz').read_bytes()
        assert hashlib.sha256(b).hexdigest()==pin
        rows=gzip.decompress(b).decode().splitlines()
        assert all(re.fullmatch(r'[ACGTN]{16}-1',r)for r in rows)
        info.append([arm,len(rows),len(set(rows)),len(set(r.split('-')[-1] for r in rows))])
    save(out/'barcodes255.tsv','arm rows unique_barcodes unique_suffixes',info)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))

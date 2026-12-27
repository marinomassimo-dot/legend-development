"""Reproduce the WWOX junction audit from local public reference and libraries."""
from pathlib import Path
import hashlib,csv,subprocess,sys,json
src=Path(sys.argv[1])
for row in csv.DictReader(open('ena.tsv'),delimiter='\t'):
    run=row['run_accession']
    path=src/(run+'.fastq.gz')
    assert path.stat().st_size==int(row['fastq_bytes'])
    with path.open('rb') as f:
        assert hashlib.file_digest(f,'md5').hexdigest()==row['fastq_md5']
        f.seek(0)
        data=subprocess.check_output(['./scan'],stdin=f)
    assert int(data.splitlines()[0].split()[1])==int(row['read_count'])
    Path(run+'.tsv').write_bytes(data)

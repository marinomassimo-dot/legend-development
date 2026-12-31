"""Public mouse cortex. File check, R1 only. One transient file per run."""
from pathlib import Path
import csv,sys
from resume import fetch
from finish_range import complete
folder=Path(sys.argv[1])
table=Path(__file__).parent/'public_ctx.tsv'
for row in csv.DictReader(table.open(),delimiter='\t'):
    try:fetch(row,folder,'both',mate=1)
    except AssertionError:
        part=folder/(row['run_accession']+'_1.fastq.partial')
        if not part.exists() or part.stat().st_size>=int(row['fastq_bytes'].split(';')[0]):raise
        complete(folder,table,row['run_accession'],mate=1)

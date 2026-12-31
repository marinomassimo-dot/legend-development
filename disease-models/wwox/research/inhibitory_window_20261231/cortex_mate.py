"""Call with scratch directory already containing scan and verified combined.tsv."""
from pathlib import Path
import csv,sys
from resume import fetch
from finish_range import complete
folder=Path(sys.argv[1])
table=Path(__file__).parent/'public_ctx.tsv'
rows=list(csv.DictReader(table.open(),delimiter='\t'))
# Alternate genotypes and finish corresponding runs for each label together.
for j in range(0,10,2):
    for k in [j,j+10]:
        for row in rows[k:k+2]:
            try:fetch(row,folder,'both',mate=2)
            except AssertionError:
                part=folder/(row['run_accession']+'_2.fastq.partial')
                if not part.exists() or part.stat().st_size>=int(row['fastq_bytes'].split(';')[1]):raise
                complete(folder,table,row['run_accession'],mate=2)

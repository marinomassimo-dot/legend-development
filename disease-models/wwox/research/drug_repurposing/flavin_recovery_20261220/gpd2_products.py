"""Transcript sensitivity against specified mouse proteins. No translation inference."""
import csv
import gzip
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
from gpd2_span import annotation, checked
from isoforms import contains_orfs, fasta

ACCESSION = dict(GPD2='Q64521', IMMP2L='Q8BPT6', SLC16A7='O70451', SLC23A2='Q9EPR4', GPD1='P13707')


def run(root, fasta_dir):
    tx, span = annotation(root)
    target = {}
    for symbol, acc in ACCESSION.items():
        (header, aa), = fasta(fasta_dir / (symbol + '.fa'))
        assert header.split('|')[1] == acc and 'OX=10090 ' in header
        target[symbol] = aa
    match = {}
    for name, seq in fasta(checked(1, root / 'reference_ensembl_r92')):
        key = name.split()[0]
        if key in tx and tx[key][0] in target:
            g = tx[key][0]
            match[key] = contains_orfs(seq, target[g], [])[0]
    writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    writer.writerow('context gene uniprot aa_sha256 exact_transcripts other_coding_transcripts ref_tpm ko_tpm delta omit_min omit_max other_delta'.split())
    for i, series, groups in [(3, 'GSE158682', [('cortex', 'CRTX_S_Ctrl_', 'CRTX_S_KO_')]),
                              (4, 'GSE158681', [('hippocampus', 'S_Ctrl_', 'S_KO_'),
                                                ('nestin', 'N_Ctrl_', 'N_KO_'), ('null', 'WT_', 'KO_')])]:
        with gzip.open(checked(i, root / 'geo' / series), 'rt') as f:
            reader = csv.reader(f, delimiter='\t')
            header = next(reader)[3:]
            counts = {row[0]: np.asarray(row[3:], float) for row in reader if row[0] in match}
        assert counts.keys() == match.keys()
        for model, first, second in groups:
            a, b = [[i for i, n in enumerate(header) if n.startswith(x)] for x in (first, second)]
            def delta(v, omit=None):
                z = np.log2(1 + v)
                return z[[j for j in b if j != omit]].mean() - z[[j for j in a if j != omit]].mean()
            for g, seq in target.items():
                exact, rest = [sorted(k for k in match if tx[k][0] == g and match[k] == yes) for yes in (True, False)]
                assert exact or rest
                if exact:
                    e = sum(counts[k] for k in exact)
                    drops = [delta(e, j) for j in a+b]
                    result = [round(x, 5) for x in (e[a].mean(), e[b].mean(), delta(e), min(drops), max(drops))]
                else:
                    result = ['NA'] * 5
                other = round(delta(sum(counts[k] for k in rest)), 5) if rest else 'NA'
                writer.writerow([model, g, ACCESSION[g], sha256(seq.encode()).hexdigest(),
                                 ','.join(exact) or 'NA', ','.join(rest) or 'NA', *result, other])


if __name__ == '__main__':
    run(*map(Path, sys.argv[1:]))

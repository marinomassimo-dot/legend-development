"""Refuse paired comparisons made under inconsistent quantification settings."""
import csv
import json
from pathlib import Path
import shlex
import sys


def design(directory):
    meta = json.loads((directory / 'run_info.json').read_text())
    args = shlex.split(meta['call'])
    if not {'quant', '--single', '--rf-stranded', '--plaintext'} <= set(args):
        raise ValueError(f'quantification mode mismatch in {directory}')
    return (meta['kallisto_version'], meta['index_version'],
            int(args[args.index('-l') + 1]), int(args[args.index('-s') + 1]),
            Path(args[args.index('-i') + 1]).resolve())


def validate(parent):
    rows = []
    for panel in ('ext_short', 'ext_compete'):
        for j in range(6):
            name = 'SRR1245354' + str(j)
            ctrl = parent / 'ext_short' / name / 'raw'
            subset = parent / 'restricted' / panel / name
            if not (ctrl / 'valid').is_file() or not (subset / 'valid').is_file():
                raise ValueError('incomplete library ' + name)
            ref, cfg = design(ctrl), design(subset)
            if (ref[:4] != cfg[:4] or ref[2:4] != (200, 50)
                    or cfg[4] != (parent / panel / 'tx.idx').resolve()):
                raise ValueError(f'configuration mismatch {panel} {name}')
            other = parent / panel / name / 'raw'
            if (other / 'valid').exists() and design(other) != cfg:
                raise ValueError('reference mismatch ' + name)
            counts = parent / 'restricted' / (name + '.txt')
            full, selected, words = map(int, counts.read_text().split())
            for directory, expected in ((ctrl, full), (subset, selected)):
                meta = json.loads((directory / 'run_info.json').read_text())
                if expected != meta['n_processed']:
                    raise ValueError('input discrepancy ' + name)
            rows.append([name, panel, *cfg[:4], full, selected, words])
    return rows


if __name__ == '__main__':
    rows = validate(Path(sys.argv[1]))
    with (Path(sys.argv[2]) / 'settings.tsv').open('w') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow('run panel kallisto index fragment_mean fragment_sd reads selected words'.split())
        writer.writerows(rows)

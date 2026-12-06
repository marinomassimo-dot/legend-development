#!/usr/bin/env python3
"""ADV-572: find repository lines that carry a review-derived WWOX statement, by wording and by identifier.

Scope: tracked text files (git ls-files), minus the two large registries (reached through
registry_records.py instead, per framework/scripts/README.md) and minus this audit's own folder.
Unit: one line. A pattern needs ALL its regexes to hold on the same line (case-insensitive).
Output: TSV  pattern_id <TAB> file:line <TAB> window around the first match (<=300 chars).
Run from the repository root:  python3 -I <this file> <out.tsv>
"""
import re
import subprocess
import sys

OUT = sys.argv[1]
SELF = 'adv572_review_citation_audit_sci_20261206/'
LARGE = ('disease-models/wwox/registries/paper_registry_current.md',
         'disease-models/wwox/registries/literature_tracking_log_current.md',
         'disease-models/wwox/registries/fulltext_read_receipts.jsonl')
WW = r'WWOX|Wwox|WOREE|WOX1'
PATTERNS = {
    # identifiers of the review and of its cited anchor
    'ID_review': [r'41898755|PMC13026608|ijms27062899|10\.3390/ijms27062899|Cannabidiol in Developmental Epilepsy'],
    'ID_santos': [r'37566028|PMC10416870|cells12151949|Treating Hyperexcitability in Human Cerebral Organoids'],
    # wording of the unsupported or partly supported statements
    'W1_cbd_in_wwox_organoid': [r'cannabidiol|\bCBD\b', WW, r'organoid'],
    'W2_restored_inhibitory_tone': [r'restored interneuron|interneuron-mediated inhibitory|inhibitory tone', r'cannabidiol|\bCBD\b'],
    'W3_cbd_nkcc1_kcc2': [r'NKCC1|KCC2', r'cannabidiol|\bCBD\b'],
    'W4_excess_progenitor_proliferation': [r'(excessive|increased|enhanced|aberrant)[^.]{0,40}(progenitor|NPC|radial glia)[^.]{0,40}prolifer', WW],
    'W5_impaired_neuronal_migration': [r'(impaired|defective|abnormal|disrupted)[^.]{0,20}(neuronal )?migration', WW],
    'W6_4ap_hypersynchronous': [r'hypersynchron', r'4-aminopyridine|4-AP|4AP', WW],
    'W7_early_seizure_control_wwox': [r'(early|delayed|timely)[^.]{0,40}(seizure control|seizure suppression|intervention)[^.]{0,80}(outcome|cognit|disease-modif)', WW],
    'W8_stage_window_wwox': [r'120.{1,3}200|neonatal/perinatal|critical onset period|culture days', WW],
    'W9_profound_ei_imbalance': [r'profound[^.]{0,40}(imbalance|E/I)', WW],
    'W10_rescue_differentiation': [r'(ectopic|re-?introduc|restor)[^.]{0,40}WWOX[^.]{0,80}(differentiation|hyperexcit)', r'organoid'],
}


def tracked():
    out = subprocess.run(['git', 'ls-files'], capture_output=True, text=True, check=True).stdout.split('\n')
    return [f for f in out if f and f not in LARGE and SELF not in f
            and f.rsplit('.', 1)[-1].lower() in ('md', 'tsv', 'json', 'jsonl', 'txt', 'csv', 'html', 'yaml', 'yml', 'py', 'js')]


rows = []
files = tracked()
for f in files:
    try:
        text = open(f, encoding='utf-8', errors='replace').read()
    except OSError:
        continue
    for n, line in enumerate(text.split('\n'), 1):
        if len(line) < 20:
            continue
        for pid, regs in PATTERNS.items():
            if all(re.search(r, line, re.I) for r in regs):
                m = re.search(regs[0], line, re.I)
                w = ' '.join(line[max(0, m.start() - 140):m.end() + 160].split())
                rows.append((pid, '%s:%d' % (f, n), w))
with open(OUT, 'w') as fh:
    fh.write('pattern\tfile:line\twindow\n')
    for r in rows:
        fh.write('\t'.join(r) + '\n')
from collections import Counter
print('files scanned', len(files))
for k, v in sorted(Counter(r[0] for r in rows).items()):
    print(k, v)

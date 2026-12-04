#!/usr/bin/env python3
"""ADV-456 items (a) and (b): from public RefSeq GenBank text fetched 2026-12-04 (raw files kept outside git,
sha256 in the output header).

(b) Does the 3' remnant of the 229 bp T4 record keep the transcript's polyadenylation signal?
    Input: NM_016373.4 GenBank record. Exon 9 = mRNA 1182..2241 (genomic GRCh38 79,211,608..79,212,667, plus strand),
    polyA_signal_sequence annotated by RefSeq at 2217..2222, polyA_site 2241. The record's deleted core is
    GRCh38 79,211,588..79,211,816 (ClinVar innerStart/innerStop; outer ends unknown, so this is a minimum).
(a) Gene content of the genomic window 79,100,001..79,405,000 (RefSeq annotation, GCF_000001405.40) against the
    deleted cores of the 99 kb and 299 kb records, and where the coding sequence of MAF lies.

Usage: python3 -I polya_and_gene_content_adv456.py <NM_016373_4.gb> <region_79100001_79405000.gb> <region_MAF_79590001_79601000.gb>
"""
import re
import sys


def feature_blocks(text):
    feat = text[text.index('\nFEATURES'):text.index('\nORIGIN')]
    for m in re.finditer(r'\n {5}(\S+) +([^\n]+)((?:\n {21}[^\n]*)*)', feat):
        yield m.group(1), m.group(2), m.group(3)


def sequence(text):
    s = text[text.index('\nORIGIN') + len('\nORIGIN'):].split('//')[0]
    return ''.join(ch for ch in s if ch.isalpha()).upper()


nm = open(sys.argv[1]).read()
seq = sequence(nm)
print('NM_016373.4 length', len(seq))
exon9 = polyA_sig = polyA_site = None
for kind, loc, body in feature_blocks(nm):
    if kind == 'exon' and loc.startswith('1182'):
        exon9 = tuple(int(x) for x in loc.split('..'))
    if kind == 'regulatory' and 'polyA_signal_sequence' in body:
        polyA_sig = tuple(int(x) for x in loc.split('..'))
        hexamer = re.search(r'hexamer: (\w+)', body).group(1)
    if kind == 'polyA_site':
        polyA_site = int(loc)
print('exon 9 (mRNA coords)', exon9, '| RefSeq polyA signal', polyA_sig, hexamer, '| polyA site', polyA_site)
G0 = 79211608          # genomic GRCh38 of mRNA position 1182 (first base of exon 9)
DEL_A, DEL_B = 79211588, 79211816
mrna = lambda g: exon9[0] + (g - G0)
print('record core GRCh38 %d..%d ; mRNA positions of the exonic part of the core: %d..%d' % (DEL_A, DEL_B, exon9[0], mrna(DEL_B)))
print('sequence at annotated signal %s (should equal %s): %s' % (polyA_sig, hexamer, seq[polyA_sig[0] - 1:polyA_sig[1]]))
print('polyA signal genomic GRCh38 %d..%d ; polyA site genomic %d' % (
    G0 + polyA_sig[0] - exon9[0], G0 + polyA_sig[1] - exon9[0], G0 + polyA_site - exon9[0]))
print('signal inside deleted core? %s' % (polyA_sig[0] <= mrna(DEL_B)))
print('3 prime UTR after the stop: stop codon ends at c.1245 = mRNA 1370; UTR length %d nt; remnant after the core %d nt'
      % (len(seq) - 1370, len(seq) - mrna(DEL_B)))
print('other canonical hexamers (AATAAA, ATTAAA) in the remnant, mRNA position (distance to polyA site):')
for h in ('AATAAA', 'ATTAAA'):
    for m in re.finditer(h, seq):
        p = m.start() + 1
        if p > mrna(DEL_B):
            print('  %s at %d (%d from site)' % (h, p, polyA_site - p))
print('Limits: core only; the true deletion may be larger (uncertain outer ends; submitter: extends beyond the assayed region).')

print('\n=== (a) gene content, RefSeq annotation window 79,100,001..79,405,000 (GRCh38)')
reg = open(sys.argv[2]).read()
off = 79100000
for kind, loc, body in feature_blocks(reg):
    if kind == 'gene':
        g = re.search(r'/gene="([^"]+)"', body).group(1)
        nums = [int(x) for x in re.findall(r'\d+', loc)]
        print('  gene %-12s %s  GRCh38 %d..%d%s' % (g, loc, off + min(nums), off + max(nums),
                                                  ' (window end)' if '>' in loc else ''))
print('  deleted cores: 99 kb record GRCh37 79,172,680..79,271,549 = GRCh38 %d..%d ; 299 kb record GRCh38 79,103,200..79,402,155' % (
    79172680 - 33897, 79271549 - 33897))
mf = open(sys.argv[3]).read()
print('=== MAF transcripts in 79,590,001..79,601,000 (NM_ = curated; XM_/XR_ = computational models)')
for kind, loc, body in feature_blocks(mf):
    if kind in ('mRNA', 'misc_RNA') and '/gene="MAF"' in body:
        tid = re.search(r'/transcript_id="([^"]+)"', body).group(1)
        nums = [int(x) for x in re.findall(r'\d+', loc)]
        print('  %s %s GRCh38 %d..%d' % (tid, kind, 79590000 + min(nums), 79590000 + max(nums)))
    if kind == 'CDS' and '/gene="MAF"' in body and 'NP_' in body:
        nums = [int(x) for x in re.findall(r'\d+', loc)]
        print('  CDS (curated protein) GRCh38 %d..%d' % (79590000 + min(nums), 79590000 + max(nums)))
print('The XM_/XR_ MAF models listed in the first window run from GRCh38 79,202,622 (their 3 prime end, minus strand) upward;')
print('the curated MAF CDS lies at about 79.594 to 79.600 Mb, outside both cores (299 kb core ends 79,402,155).')

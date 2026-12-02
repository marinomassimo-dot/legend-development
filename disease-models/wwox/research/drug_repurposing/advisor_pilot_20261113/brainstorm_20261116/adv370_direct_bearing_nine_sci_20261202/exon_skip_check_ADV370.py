#!/usr/bin/env python3
"""ADV-370: exon table and exon-skip first-stop residue from the RefSeq record NM_016373.4 (NCBI efetch, public, no key).
Usage: python3 -I exon_skip_check_ADV370.py   (needs network; read-only; writes nothing)
Computation by SCI 2026-12-02; the exon table is read from the GenBank 'exon' features, not from ClinVar.
Caveat: the rows for exon 1 (start codon) and exon 9 (natural stop) are not meaningful as skip products."""
import re, urllib.request
gb = urllib.request.urlopen("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NM_016373.4&rettype=gb&retmode=text", timeout=60).read().decode()
ex = [(int(a), int(b)) for a, b in re.findall(r'^     exon\s+(\d+)\.\.(\d+)', gb, re.M)]
cs = int(re.search(r'^     CDS\s+(\d+)\.\.', gb, re.M).group(1))
seq = ''.join(re.findall(r'[acgt]+', gb.split('ORIGIN')[1])).upper()
bb = 'TCAG'; aa = 'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'
code = {x+y+z: aa[i] for i, (x, y, z) in enumerate((x, y, z) for x in bb for y in bb for z in bb)}
def stop(s):
    for i in range(0, len(s)-2, 3):
        if code[s[i:i+3]] == '*': return i//3 + 1
def skip(ns):
    m = ''.join(seq[a-1:b] for n, (a, b) in enumerate(ex, 1) if n not in ns)
    return stop(m[cs-1:])
for n, (a, b) in enumerate(ex, 1):
    print(f"exon {n}: c.{a-cs+1} to c.{b-cs+1}  len {b-a+1}  mod3 {(b-a+1)%3}  skip -> first stop at residue {skip((n,))}")
print("skip exons 5+6 ->", skip((5, 6)), "; 4+5 ->", skip((4, 5)))

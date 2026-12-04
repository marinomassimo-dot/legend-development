#!/usr/bin/env python3
"""ADV-456: record-level fields of the 16 ClinVar T3/T4 records (ADV-453), from VCV XML fetched on 2026-12-04
(NCBI E-utilities efetch db=clinvar rettype=vcv; raw files kept OUTSIDE git, sha256 in OUTPUT header).

Prints only record-level fields: name, type, gene list as ClinVar prints it, each location with inner/outer
start/stop, classification, review status, submitter, method, structural-variant method, condition label,
comment text of the submission. It deliberately does NOT print sample age, sex, indication or any
phenotype of the tested person (no individual-level detail in the repository).

Usage: python3 -I parse_clinvar_vcv_adv456.py <raw_dir> <vcv_id> [<vcv_id> ...]
"""
import sys
import os
import xml.etree.ElementTree as ET


def redact(text):
    """Drop any sentence that narrates one person (no individual-level detail in the repository)."""
    import re
    out = []
    for sent in re.split(r'(?<=[.!?])\s+', text):
        if re.search(r'de novo in an individual|\bIn a (girl|boy|patient|child)\b|an individual affected with', sent):
            out.append('[sentence about one individual omitted]')
        else:
            out.append(sent)
    return ' '.join(out)


def loc_str(sl):
    keys = ('Assembly', 'outerStart', 'innerStart', 'innerStop', 'outerStop', 'start', 'stop', 'variantLength')
    return ' '.join('%s=%s' % (k, sl.get(k)) for k in keys if sl.get(k) is not None)


def main(raw, ids):
    for i in ids:
        root = ET.parse(os.path.join(raw, 'vcv_%s.xml' % i)).getroot()
        va = root.find('VariationArchive')
        print('=== VCV%09d | %s | %s | v%s | last updated %s' % (
            int(i), va.get('VariationName'), va.get('VariationType'), va.get('Version'), va.get('DateLastUpdated')))
        rec = va.find('ClassifiedRecord')
        sa = rec.find('SimpleAllele')
        if sa is None:
            sa = rec.find('Haplotype')
        genes = sa.findall('./GeneList/Gene')
        print('  genes as printed (%d): %s' % (len(genes), '; '.join(
            '%s [%s]' % (g.get('Symbol'), g.get('RelationshipType')) for g in genes)))
        for sl in sa.findall('./Location/SequenceLocation'):
            print('  allele location:', loc_str(sl))
        gc = rec.find('./Classifications/GermlineClassification')
        print('  classification: %s | %s | evaluated %s | submissions %s' % (
            gc.findtext('Description'), gc.findtext('ReviewStatus'), gc.get('DateLastEvaluated'),
            gc.get('NumberOfSubmissions')))
        for rc in rec.findall('./RCVList/RCVAccession'):
            print('  RCV title: %s' % rc.get('Title'))
        for ca in rec.findall('./ClinicalAssertionList/ClinicalAssertion'):
            acc = ca.find('ClinVarAccession')
            cl = ca.find('Classification')
            print('  SCV %s | %s (%s) | %s | evaluated %s' % (
                acc.get('Accession'), acc.get('SubmitterName'), acc.get('OrganizationCategory'),
                cl.findtext('GermlineClassification'), cl.get('DateLastEvaluated')))
            for m in ca.findall('./ObservedInList/ObservedIn/Method'):
                print('    method: %s | %s' % (m.findtext('MethodType'), '; '.join(
                    '%s=%s' % (a.get('Type'), (a.text or '').strip()) for a in m.findall('./MethodAttribute/Attribute'))))
            for sl in ca.findall('./SimpleAllele/Location/SequenceLocation'):
                print('    submitted location:', loc_str(sl))
            for a in ca.findall('./SimpleAllele/AttributeSet/Attribute'):
                print('    submitted attribute: %s=%s' % (a.get('Type'), (a.text or '').strip()))
            for t in ca.findall('./TraitSet/Trait'):
                print('    submitted condition:', ' | '.join((n.text or '').strip() for n in t.findall('./Name/ElementValue')))
            for a in ca.iter('Attribute'):
                if a.get('Type') == 'AssertionMethod':
                    print('    assertion method: %s' % (a.text or '').strip())
            for c in ca.iter('Comment'):
                print('    submitter comment: %s' % redact(' '.join((c.text or '').split())))
            for c in ca.findall('./ObservedInList/ObservedIn/ObservedData/Attribute'):
                if c.get('Type') == 'Description':
                    d = (c.text or '').strip()
                    print('    observed-data description: %s' % (d if d == 'not provided' else
                          '[present, %d characters, omitted: may carry patient-level narrative]' % len(d)))
            for c in ca.findall('./ObservedInList/ObservedIn/ObservedData/Comment'):
                print('    observed-data comment: %s' % (c.text or '').strip())


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])

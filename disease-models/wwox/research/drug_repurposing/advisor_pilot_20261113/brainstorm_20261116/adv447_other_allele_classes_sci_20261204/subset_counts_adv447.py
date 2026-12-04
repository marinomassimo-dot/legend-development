#!/usr/bin/env python3
"""ADV-447: outcome counts for PIA S1 patients grouped by the TYPE of in-frame exon-level allele they carry.
AGGREGATE ONLY: numerator/assessed per outcome per group; no patient number, age, sex, origin or variant-to-patient
link is printed. Reuses the loader and outcome definitions of ADV-415 (count_class_aggregates.py) unchanged.
Groups (by the 'Mutation type' field): G_ex7 = at least one allele 'in frame deletion exon 7';
G_ex68del = at least one allele 'in frame deletion exon(s) 6-8'; G_I = any in-frame exon-level allele (ADV-415 class I).
Usage: python3 -I subset_counts_adv447.py <path to count_class_aggregates.py>
"""
import sys, re, importlib.util
spec = importlib.util.spec_from_file_location('cca', sys.argv[1])
cca = importlib.util.module_from_spec(spec); spec.loader.exec_module(cca)

rows = cca.load_piard()
out = cca.piard_outcomes(rows)
mtype = rows['Mutation type']
groups = {
    'G_ex7 (at least one in-frame exon 7 deletion allele)': [p for p, s in mtype.items() if re.search(r'in frame deletion exon 7', s, re.I)],
    'G_ex68del (at least one in-frame exon 6-8 deletion allele)': [p for p, s in mtype.items() if re.search(r'in frame deletion exons? 6-8', s, re.I)],
    'G_I (any in-frame exon-level allele; = ADV-415 class I)': [p for p, s in mtype.items() if re.search(r'in frame', s, re.I)],
}
for g, ps in groups.items():
    print('\n##', g, '| patients:', len(ps))
    for (dom, name), (field, test, isna) in out.items():
        if dom == 'D10':
            continue
        num = den = nr = 0
        for p in ps:
            v = rows.get(field, {}).get(p)
            if v is None or isna(v):
                nr += 1; continue
            try:
                hit = test(v)
            except Exception:
                nr += 1; continue
            den += 1; num += 1 if hit else 0
        print('  %-3s %-52s %d/%d%s' % (dom, name, num, den, (' (nr %d)' % nr) if nr else ''))

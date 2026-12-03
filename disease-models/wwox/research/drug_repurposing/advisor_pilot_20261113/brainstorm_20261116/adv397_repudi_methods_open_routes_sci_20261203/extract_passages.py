import re, xml.etree.ElementTree as ET
# Run from this folder: python3 -I extract_passages.py  -> delegate_input/PASSAGES_OPEN_SOURCES.md
def load(p):
    root = ET.parse(p).getroot()
    par = {c: pp for pp in root.iter() for c in pp}
    paras = list(root.iter('p'))
    def sec(e):
        out = []
        while e in par:
            e = par[e]
            if e.tag == 'sec':
                t = e.find('title')
                if t is not None:
                    out.append(re.sub(r'\s+', ' ', ''.join(t.itertext())).strip())
        return ' > '.join(reversed(out))
    return [(i, re.sub(r'\s+', ' ', ''.join(x.itertext())).strip(), sec(x)) for i, x in enumerate(paras)]

jobs = [
 ('P1', 'Breton et al. 2021, Neurobiol Dis (PMID 34634460, PMC8609180), Methods and Results', 'routes/r8_efetch_PMC8609180.xml', [43, 10]),
 ('P2', 'Abdeen et al. 2013, J Cell Physiol (PMID 23254685, PMC3943428), generation of the floxed allele', 'routes/r8_efetch_PMC3943428.xml', [8, 13, 14]),
 ('P3', 'Steinberg and Aqeilan 2021, Cells (PMID 34831305, PMC8623516), review, restatement', 'routes/r7_efetch_PMC8623516.xml', [24]),
 ('P4', 'Repudi et al. 2021, EMBO Mol Med (PMID 34747138, PMC8649866), Introduction restatement', 'routes/r7_efetch_PMC8649866.xml', [9]),
 ('P5', 'Obeid et al. 2026, Mol Ther Nucleic Acids (PMID 42422765, PMC13343157), Introduction restatement', 'routes/r7_efetch_PMC13343157.xml', [7]),
]
out = ['# PASSAGES (verbatim from open full text via NCBI efetch db=pmc, fetched 2026-12-03; paragraph text only)\n']
for pid, label, f, idx in jobs:
    ps = load(f)
    for i in idx:
        n, t, s = ps[i]
        out.append(f'## {pid}.{i}  {label}\nLocator: efetch XML paragraph index {n} (own parse of p elements in document order); section path: {s or "(unlabelled)"}\n\n> {t}\n')
open('delegate_input/PASSAGES_OPEN_SOURCES.md', 'w').write('\n'.join(out))

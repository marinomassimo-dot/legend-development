"""Build SOURCE_LINES_ADV432.md for the blind reader (ADV-432).

Reads untrusted downloaded JSON and held XML as data only, copies verbatim abstracts and named
passages, and DROPS every sentence that carries a vector dose, titre or amount (the repo rule: no
dose, titre or amount of any vector or drug in any file). Usage:
  python3 -I build_source_lines_adv432.py OUTFILE META_JSON_1 META_JSON_2 ... --ft FT_JSON... --xml XML --dossier FILE...
"""
import json, re, sys

DOSE = re.compile(r"(\bvg\b|vector genome|×\s*10|x\s*10|\b10\^|genome copies|GC/kg|vg/kg|mg/kg|\bmg\b)", re.I)


def sentences(t):
    return re.split(r"(?<=[.!?])\s+", t)


def redact(t):
    out, dropped = [], 0
    for s in sentences(t):
        if DOSE.search(s):
            dropped += 1
            out.append("[sentence with a dose or amount omitted by the builder]")
        else:
            out.append(s)
    return " ".join(out), dropped


def strip_xml(path):
    t = open(path, encoding="utf8").read()
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", t)


def passage(t, pat, before=0, after=900):
    m = re.search(pat, t)
    if not m:
        return None
    return t[max(0, m.start() - before): m.start() + after]


def main():
    args = sys.argv[1:]
    out = args[0]
    metas, fts, xml, dossiers = [], [], None, []
    mode = "meta"
    for a in args[1:]:
        if a == "--ft":
            mode = "ft"; continue
        if a == "--xml":
            mode = "xml"; continue
        if a == "--dossier":
            mode = "dos"; continue
        {"meta": metas, "ft": fts, "dos": dossiers}.get(mode, []).append(a) if mode != "xml" else None
        if mode == "xml":
            xml = a
    lines = ["# SOURCE LINES ADV-432 (verbatim; dose sentences omitted by the builder)\n"]
    n_drop = 0
    sid = 0
    for p in metas:
        d = json.load(open(p))
        for a in d["articles"]:
            pm = a["identifiers"].get("pmid")
            if pm not in KEEP_ABS:
                continue
            sid += 1
            ab, dr = redact(a.get("abstract") or "")
            n_drop += dr
            lines.append(f"\n## S{sid}  PMID {pm}  ({a['title']})  [PubMed abstract, fetched 2026-12-04]\n{ab}\n")
    for p in fts:
        d = json.load(open(p))
        for a in d["articles"]:
            pm = a["identifiers"].get("pmid")
            t = re.sub(r"\s+", " ", a.get("full_text") or "")
            for label, pat, b, af in PASSAGES.get(pm, []):
                ps = passage(t, pat, b, af)
                sid += 1
                if ps is None:
                    lines.append(f"\n## S{sid}  PMID {pm}  {label}: passage not found by builder\n")
                    continue
                ps, dr = redact(ps)
                n_drop += dr
                lines.append(f"\n## S{sid}  PMID {pm}  {label}  [open full text, passage]\n{ps}\n")
    if xml:
        t = strip_xml(xml)
        for label, pat, b, af in XML_PASSAGES:
            ps = passage(t, pat, b, af)
            sid += 1
            if ps is None:
                lines.append(f"\n## S{sid}  held review XML  {label}: passage not found by builder\n")
                continue
            ps, dr = redact(ps)
            n_drop += dr
            lines.append(f"\n## S{sid}  PMID 42134074 (held review, XML)  {label}\n{ps}\n")
    for p in dossiers:
        t = open(p, encoding="utf8").read()
        sid += 1
        ps, dr = redact(t)
        n_drop += dr
        lines.append(f"\n## S{sid}  held dossier {p.split('/')[-1]} (whole text, builder-redacted)\n{ps}\n")
    for label, text in EXTRA:
        sid += 1
        ps, dr = redact(text)
        n_drop += dr
        lines.append(f"\n## S{sid}  {label}\n{ps}\n")
    lines.append(f"\n[builder: {n_drop} sentences omitted for carrying a dose or amount]\n")
    open(out, "w", encoding="utf8").write("\n".join(lines))
    print("blocks", sid, "dropped", n_drop)


KEEP_ABS = {"35715566", "35715567", "37455203", "41360993", "41360995", "39804575", "41724580", "42389831",
            "37165777", "31909089", "42136830", "37731145"}

PASSAGES = {
    "41641323": [
        ("TSHA-102 pediatric study and Part A results", r"4\.1\.1\.3 REVEAL pediatric", 0, 3400),
        ("Part B", r"4\.1\.1\.5 Part B", 0, 700),
        ("NGN-401 route, trial and early results", r"4\.1\.2\.2 Route of administration", 0, 3600),
        ("NGN-401 high-dose safety event", r"4\.1\.2\.5 The high-dose safety event", 0, 1700),
    ],
    "41724580": [
        ("Results opening", r"3 Results", 0, 1800),
        ("Two youngest, natural history comparator", r"The two youngest patients in this study", 600, 900),
        ("Dyskinesia aggregate", r"Ten of the 13 patients experienced dyskinesia", 0, 600),
    ],
}

XML_PASSAGES = [
    ("STRONG hold sentence", r"Concerns for DRG toxicity identified in NHPs", 400, 900),
    ("STEER and sensory cases", r"The STEER phase 3 clinical trial", 0, 1400),
    ("STRENGTH sentence as printed in the review", r"The STRENGTH phase 3b study", 0, 900),
    ("GAN sentence", r"Four IT doses were tested in 14 participants", 400, 900),
    ("SPG50 sentence", r"Spastic paraplegia type 50 \(SPG50\) With supportive", 0, 1500),
]

EXTRA = [
    ("PMID 37165777 (Bugiani 2023, Ann Clin Transl Neurol) [PubMed abstract, 2026-12-04]",
     "OBJECTIVE: Mucopolysaccharidosis type IIIA (MPSIIIA) caused by recessive SGSH variants results in sulfamidase deficiency, leading to neurocognitive decline and death. No disease-modifying therapy is available. The AAVance gene therapy trial investigates AAVrh.10 overexpressing human sulfamidase (LYS-SAF302) delivered by intracerebral injection in children with MPSIIIA. Post-treatment MRI monitoring revealed lesions around injection sites. Investigations were initiated in one patient to determine the cause. RESULTS: MRI revealed focal lesions around injection sites with onset from 3 months after therapy, progression until 7 months post therapy with subsequent stabilization and some regression. The patient had transient slight neurological signs and is following near-normal development. No evidence of viral or immunological/inflammatory cause was found. Immunohistochemistry showed immature oligodendrocytes and astrocytes, oligodendrocyte apoptosis, strong intracellular and extracellular sulfamidase expression and hardly detectable intracellular or extracellular heparan sulfate. INTERPRETATION: Results suggest that intracerebral gene therapy with local sulfamidase overexpression leads to dysfunction of transduced cells close to injection sites, with extracellular spilling of lysosomal enzymes. This alters extracellular matrix composition, depletes heparan sulfate, impairs astrocyte and oligodendrocyte function, and causes cystic white matter degeneration at the site of highest gene expression. The AAVance trial results will reveal the potential benefit-risk ratio of this therapy."),
    ("PMID 31909089 (Hocquemiller 2020) [PubMed abstract excerpt, 2026-12-04]",
     "To study SGSH distribution in the brain of large animals, LYS-SAF302 was injected into the subcortical white matter of dogs and cynomolgus monkeys. Increases of SGSH enzyme activity of at least 20% above endogenous levels were detected in 78% (dogs 4 weeks after injection) and 97% (monkeys 6 weeks after injection) of the total brain volume."),
    ("PMID 42136830 (Haque 2026, Front Med) [PubMed abstract excerpt, 2026-12-04]",
     "To evaluate central nervous system biodistribution, we quantified vector genome (vg) copies of five rAAV9 vectors in cynomolgus macaques following ICM or lumbar IT delivery. A total of 48 animals were followed across five studies. RESULTS: At comparable doses and times, IT and ICM delivery led to widespread and consistent distribution of vector genomes, approximating 1 vg/diploid host genome throughout the brain at the higher doses tested."),
    ("PMID 41212308 (frameless delivery, 2 patients) abstract excerpt", "Two patients with a confirmed diagnosis of AADCD underwent frameless stereotactic gene therapy. Over 2 months, both patients demonstrated reduced oculogyric crises, diminished hyperkinesis, and improved head control, with no significant adverse events."),
    ("ADV-413 result lines 10-11 (held; condensed by the builder author, not verbatim)",
     "onset is reported from birth to 10 months (cohort median 5 weeks, literature median 8.6 weeks); development, motor and language sit at a floor (all or almost all cohorts: 33 of 33 not walking, 33 of 33 not speaking, 31 of 32 not sitting). Printed class information: onset p = .65 between classes; the clinic-facing readout is survival-class membership. No Bayley, Vineland, GMFCS or developmental quotient with scores for WWOX disease was found."),
    ("RP-040 result lines (held, `regional_reach_neonatal_aav9_sci_20261121/RESULT_REGIONAL_REACH_SCI_20261121.md` lines 6-7)",
     "Verdict by the registered rule: not reached. The deciding rows are not independently verified, so the result is a PROVISIONAL LEAN toward PLATFORM-LOW, carried as a lead and not as a result. Mouse, neonatal ICV or neonatal intracisternal AAV9, synapsin promoter, per-region read."),
    ("ADV-428 result lines (held, `adv428_replacement_mutant_background_sci_20261204/RESULT_ADV428_SCI_20261204.md` Answer first items 1-3)",
     "The join, whether a residual product lowers the function of an added copy, has no direct WWOX datum, in either direction, in the held record or in the PubMed searches. Replacement applied to G372R-homozygous organoids lowered event rate, amplitude and active regions; there is no reference arm that could have shown interference, so this is no result of either kind on interference. Interference evidence in WWOX: none direct."),
    ("ADV-412 map line (held, `adv412_gene_replacement_map_sci_20261204/MAP_GENE_REPLACEMENT_ADV412_SCI_20261204.md`, row R2d and section 6)",
     "R2d timing, S8: ICV at P1, P2, P3, P5 in the S8 panels; survival to P40 and to P300 (P1 and P5 only, n = 6 and 7). Window (P0 to P5 only), a cerebellar efficacy endpoint never measured, irreversibility, unmeasured expression ceiling, transgene immunity for a null-like class."),
]

if __name__ == "__main__":
    main()

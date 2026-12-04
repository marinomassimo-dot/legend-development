"""Build the blind-reader input for ADV-428: the adjudication (sections 0 to 6 of the RESULT)
and the verbatim cited lines. Run: python3 -I build_blind_input_adv428.py <worktree_root>"""
import sys

root = sys.argv[1].rstrip("/") + "/"
B = root + "disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/"
D = B + "adv428_replacement_mutant_background_sci_20261204/"
out = D + "delegate_blind/"
res = open(D + "RESULT_ADV428_SCI_20261204.md").read()
adj = res.split("## 7. Predictions scored")[0]
open(out + "INPUT_ADJUDICATION.md", "w").write(adj)


def lines(path, spans, label):
    L = open(root + path).read().split("\n")
    s = ["### " + label + " (" + path + ")"]
    for a, b in spans:
        for i in range(a, b + 1):
            s.append("L%d: %s" % (i, L[i - 1][:900]))
    return "\n".join(s)


A = "disease-models/wwox/"
P = A + "research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/"
parts = [
    lines(A + "analysis/woree_therapeutic_class_census_20260921.md", [(252, 252), (376, 377)], "census"),
    lines(A + "analysis/tx007_genotype_class_ceiling_20260921.md", [(134, 137)], "tx007 ceiling"),
    lines(A + "analysis/wwox_missense_abundance_lysis_census_20260922.md", [(81, 81)], "lysis census row 7"),
    lines(A + "research/experiment_ledger_current.md", [(493, 497), (504, 509), (524, 527)], "experiment ledger -07"),
    lines(P + "adv140_aqeilan_fig6_sci_20261121/RESULT_ADV140_AQEILAN_FIG6_SCI_20261121.md", [(14, 14), (17, 17), (24, 25), (27, 30), (35, 36), (48, 48)], "ADV-140"),
    lines(P + "adv414_replacement_time_course_brief_sci_20261204/COLLABORATOR_BRIEF_REPLACEMENT_EXPRESSION_TIME_COURSE.md", [(9, 9)], "ADV-414 brief"),
    lines(P + "adv423_strategy_allele_matrix_sci_20261204/MATRIX_STRATEGY_BY_ALLELE_CLASS_ADV423.md", [(12, 12), (52, 52), (101, 101)], "ADV-423 matrix"),
    lines(P + "adv412_gene_replacement_map_sci_20261204/MAP_GENE_REPLACEMENT_ADV412_SCI_20261204.md", [(20, 20), (101, 102)], "ADV-412 map"),
]
extra = (
    "PubMed abstract facts as retrieved 2026-12-04 (quoted in the adjudication; nothing else of these papers is supplied): "
    "PMID 14526170 abstract says WWOX isoforms lacking SDR exons localise to the nucleus 'possibly functioning as dominant negative inhibitors of full length WWOX'; "
    "PMID 12514174 abstract says a dominant negative WOX1 blocked p53-mediated apoptosis and bound p53 but not JNK1; "
    "PMID 27629717 abstract says the low-expression construct corrected motor deficits and the construct with 3- to 8-fold higher expression did not; "
    "PMID 27289174 abstract says 8 of 9 children had prevention or halting of disease, 7 of them treated presymptomatically."
)
open(out + "INPUT_CITED_LINES.md", "w").write("\n\n".join(parts) + "\n\n" + extra + "\n")
print("ok", len(adj))

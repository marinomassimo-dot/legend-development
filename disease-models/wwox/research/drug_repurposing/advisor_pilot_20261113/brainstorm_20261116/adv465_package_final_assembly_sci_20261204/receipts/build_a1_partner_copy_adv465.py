#!/usr/bin/env python3
"""ADV-465 (a): the partner copy of addendum A1 version 1.3 (python3 -I build_a1_partner_copy_adv465.py).

Same method as ADV-461 / ADV-457 (library imported unchanged; asserted counts; mapping TSV; own number and label check). The 13 replacement occurrences of the
ADV-461 copy are imported unchanged (the v1.3 text carries the same strings; counts asserted again), except:
  * h-earlier-drafts: the v1.3 sentence names drafts and versions 1.1 and 1.2,
  * brief-file-sha: unchanged,
  * two new replacements (the name A1, ADV host item: 'the name A1 used for two different addenda; rename one in the partner texts, with a mapping line'):
    the title and the 'Words that mean two things' sentence now call this addendum A1-INT (the sheet's name),
  * the annex is rebuilt: keys D23, D24, L13 (L13 as ruled), PQ6, and now the index file name v3.5; the 'Item (v1.4 ids)' sentence names plan v1.5."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.abspath(os.path.join(HERE, ".."))
BRAIN = os.path.abspath(os.path.join(FOLDER, ".."))
sys.path.insert(0, os.path.join(BRAIN, "adv457_partner_copy_hygiene_sci_20261204", "receipts"))
sys.path.insert(0, os.path.join(BRAIN, "adv459_partner_package_self_contained_sci_20261204", "receipts"))
sys.path.insert(0, os.path.join(BRAIN, "adv461_a1_v1_2_and_partner_copy_sci_20261204", "scripts"))
sys.path.insert(0, HERE)
from partner_copy_lib_adv457 import R, build, main_write  # noqa: E402
import build_a1_partner_copy_adv461 as B461  # noqa: E402  (import only; its main block is guarded)
import key_data_adv465 as K  # noqa: E402

NAME = "ADDENDUM_A1_V1_3_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md"
SRC = os.path.join(FOLDER, NAME)
OUT = SRC.replace(".md", "_PARTNER_COPY.md")
SHA = "ee1b30425c690d3dc6cb12a5087621c937ca80818a1cab1e3cbd30c808a6b9b7"

REPS = []
for r in B461.REPS:
    if r.label == "h-earlier-drafts":
        r = R("h-earlier-drafts", r.ids, r.points_to,
              "draft 1 and versions 1.1 and 1.2 of the same date are kept unchanged beside it and the changed lines are listed separately.",
              "earlier drafts and versions of the same date exist and are not part of this package.", 1)
    REPS.append(r)
assert len(REPS) == 13, len(REPS)
REPS += [
    R("rename-title-A1-INT", "the name A1 (this addendum) -> A1-INT in the title; the replacement brief's late-arm addendum is the index page's A1",
      "the sheet's name A1-INT for this addendum; the index page v3.5 Terms define both names",
      "# Addendum A1 to the measurement brief", "# Addendum A1-INT to the measurement brief", 1),
    R("rename-words-two-meanings", "the name A1 (this addendum) -> A1-INT in the sentence on words with two meanings",
      "same; Section A1 and the antibody-census rows A1, A2, A5, A6 keep their names",
      "\"A1\" is this addendum, its Section A1 and, in Section A2, rows A1, A2, A5 and A6 of an antibody census;",
      "\"A1\" is a section of this addendum (Section A1) and, in Section A2, rows A1, A2, A5 and A6 of an antibody census, and this addendum itself is named A1-INT "
      "(the index page uses \"A1\" for another addendum, the replacement brief's optional late-arm addendum, which is not in this package);", 1),
]


def annex():
    codes = {c[0]: c for c in K.CODES}
    out = ["", "---", "", "## Annex: the codes and numbers of Section A10", "",
           "Added for the partner; nothing above this line changes meaning except the removal of internal ids, the file reference in the first "
           "paragraph, the name of this addendum (A1-INT) in the title and in the sentence on words with two meanings, and one pointer in Section A10. "
           "Section A10 uses four codes of the partner index page (`PARTNER_INDEX_V3_5_20261204.md` "
           "of this package, whose own Annex keys every code) and a numbering of sharing candidates. Nothing in Section A10 asks anything of "
           "the laboratory; the table below says who answers each code on the index page. The index page's decision D26 is the decision about this addendum itself.", "",
           "| Code | Kind | Who answers | What it is |", "|---|---|---|---|"]
    for k in ("D23", "D24", "L13"):
        c = codes[k]
        out.append(f"| {k} | {'decision' if c[1] == 'D' else 'information request'} | {c[2]} | {c[4]} |")
    out.append("| PQ6 | question | laboratory | question 6 of the eight questions of the index page; it asks the information request L13 |")
    out += ["", "**The measurement brief** to which this addendum belongs is the one the index page calls the sixth brief. **Section A10** is context about the "
            "sender's other planning (the joint plan and its sharing candidates); it asks nothing of the laboratory. **The operator** is the "
            "sender's own decision-maker on the register of this text and on the programme's choices; nothing here asks the laboratory to act as operator. "
            "The words \"funder\" and \"buy\" in the table are those of the index page's key (they name whoever decides what is paid for and ordered); "
            "this addendum states no funding term.", "", "**SC21 to SC24** are the sender's numbering of four possibilities for sharing work between briefs; Section A10 states each in "
            "words, and none needs an answer. The heading \"Item (v1.4 ids)\" of that table names the version of the sender's joint plan "
            "in which the candidates were numbered (the current plan is version 1.5; the four numbers are the same in both).", ""]
    return "\n".join(out)


if __name__ == "__main__":
    mapping = os.path.join(FOLDER, "MAPPING_A1_V1_3_adv465.tsv")
    log = os.path.join(FOLDER, "LOG_build_a1_copy_adv465.txt")
    rep = build("a1_v1_3", SRC, OUT, mapping, REPS, SHA)
    a = annex()
    with open(os.path.join(FOLDER, "ANNEX_A1_V1_3_adv465.txt"), "w", encoding="utf8") as f:
        f.write(a)
    with open(OUT, "a", encoding="utf8") as f:
        f.write(a)
    main_write(log, rep)

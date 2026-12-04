#!/usr/bin/env python3
"""ADV-457: partner copy of the variant-interference brief v1.3 (build script; python3 -I).

Source (frozen, unedited): adv452_interference_brief_v1_2_sci_20261204/COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST_V1_3_20261204.md
Copy (new file, beside the source): ..._V1_3_20261204_PARTNER_COPY.md
Mapping (this folder): MAPPING_interference_v1_3_adv457.tsv ; log: LOG_interference_v1_3_adv457.txt
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from partner_copy_lib_adv457 import R, build, main_write  # noqa: E402

BRAIN = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC_DIR = os.path.join(BRAIN, "adv452_interference_brief_v1_2_sci_20261204")
SRC = os.path.join(SRC_DIR, "COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST_V1_3_20261204.md")
OUT = SRC.replace(".md", "_PARTNER_COPY.md")
SHA = "db6b1ea7f67d08a557a5c4280076b891987ebc008d6230c9a4ea9de2656620da"

REPS = [
    R("header-coordinator-ruling", "'a ruling by the programme's coordinator' (role, no ticket id)",
      "the coordinator's decision on the interference positive control (the V3b reading, confirmed on the per-molecule Tier-2 signal), taken on 2026-12-04 after the second-read round",
      "after a ruling by the programme's coordinator on the interference positive control",
      "after a decision on the interference positive control (Section 15c)", 1),
    R("sources-S2-note-id", "ADV-428", "the programme note that adjudicated two held notes on gene replacement across allele classes (2026-12-04)",
      "| S2 | Programme note ADV-428 (2026-12-04):", "| S2 | Programme note (2026-12-04):", 1),
    R("sources-S9-rna-brief-id", "ADV-369", "the RNA readout brief (collaborator brief, c.410G>A), the first of the six briefs",
      "Programme RNA brief (ADV-369) sections 6 and 9", "Programme RNA brief sections 6 and 9", 1),
    R("sources-S10-replacement-brief-id", "ADV-414", "the replacement time-course brief (collaborator brief on mouse expression after neonatal injection)",
      "Programme replacement time-course brief (ADV-414) section 3", "Programme replacement time-course brief section 3", 1),
    R("review-read-at-abstract-level-id", "ADV-428", "the programme note that adjudicated two held notes (see S2 of the sources table)",
      "read by the programme only at abstract level in ADV-428)", "read by the programme only at abstract level)", 1),
    R("absence-statement-read-at-abstract-id", "ADV-428", "same note as above (the search record of 2026-12-04)",
      "9 read at abstract level in ADV-428;", "9 read at abstract level;", 1),
    R("absence-statement-held-files-list", "ADV-414, ADV-418, ADV-426, ADV-412, ADV-428 (five programme notes) and, in the second place, ADV-428",
      "ADV-414 replacement time-course brief; ADV-418 joint resource plan note on the sixth brief; ADV-426 second-reader review of the joint plan v1.1; ADV-412 gene-replacement map; ADV-428 the mutant-background adjudication note",
      "(ADV-414, ADV-418, ADV-426, ADV-412, ADV-428 and the other four collaborator briefs; only the ledger entry and ADV-428 hold the question)",
      "(five programme notes and the other four collaborator briefs; only the ledger entry and one of those notes hold the question)", 1),
    R("scope-of-GO-ruling-phrase", "'programme ruling' (phrase; in the v1.2 text the ticket ADV-436 stood here)",
      "the dated decision that narrowed the scope of a GO to WW1 partner engagement per total tag A (ADV-436); its content is the sentences that follow and is unchanged",
      "**Scope of a GO (programme ruling).**", "**Scope of a GO.**", 1),
    R("files-pointer-adv451-folder-prefix", "folder prefix adv451_in_frame_exon_deleted_arm_sci_20261204/ (ticket ADV-451)",
      "the programme folder holding addendum A1; the file name itself carries no id and is kept",
      "`adv451_in_frame_exon_deleted_arm_sci_20261204/ADDENDUM_A1_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md`",
      "`ADDENDUM_A1_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md`", 1),
    # ---- change record, Section 15: letters that clash with the brief's own D1, D2 and U controls and N, P, R*
    R("15a-old-term-N", "change-record letter N", "the origin tag N of version 1 (now [INF], see 15b); clashes with no live term but reads as a code",
      "its terms, such as R\\*, N and \"function\", are the old ones", "its terms, such as R\\*, the origin tag N and \"function\", are the old ones", 1),
    R("15a-adjudication-note-pointer", "pointer to the programme's result note of the first adjudication",
      "the programme result note of the adjudication of the first cold read (not travelling)",
      "Adjudication in the programme's result note; the changes in this text:", "The changes in this text:", 1),
    R("15b-heading-id-and-letters", "ADV-449; change-record letters D1 to D10",
      "ADV-449 = the cold read of version 1.1 of this brief; D1 to D10 = its ten numbered defects (they clash with the brief's own controls D1 and D2)",
      "(ADV-449 cold read of version 1.1, defects D1 to D10; version 1.1 is unedited)",
      "(a cold read of version 1.1; its defects are numbered 1 to 10 here; version 1.1 is unedited)", 1),
] + [
    R(f"15b-defect-letter-D{n}", f"change-record letter D{n}",
      f"defect {n} of the cold read of version 1.1 (the ticket of that read was ADV-449); the letter D clashes with the brief's own controls D1 and D2",
      (f"**D{n}** (blocking):" if n == 1 else f"**D{n}:**"),
      (f"**Defect {n}** (blocking):" if n == 1 else f"**Defect {n}:**"), 1)
    for n in range(1, 11)
] + [
    R("15b-old-new-names", "change-record letters [N], R*, P (old names)",
      "old names of version 1.1 of the origin tag, the corrected reference ratio and the interference condition; the current names are [INF], CR and IC",
      "the origin tag [N] is [INF]; R* is CR; the condition P is IC.",
      "the origin tag formerly written [N] is now [INF]; the former R* is now CR; the former condition P is now IC.", 1),
]

if __name__ == "__main__":
    mapping = os.path.join(HERE, "..", "MAPPING_interference_v1_3_adv457.tsv")
    log = os.path.join(HERE, "..", "LOG_interference_v1_3_adv457.txt")
    rep = build("interference_v1_3", SRC, OUT, mapping, REPS, SHA)
    main_write(log, rep)

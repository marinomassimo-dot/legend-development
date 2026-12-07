# D2 (RP-024), arm A. Reference genotype class only; not medical advice.

**(1) First experiment.** Wwox-deletion (S-KO) versus wild-type neocortical slices, P13-P17, layer II/III, extracellular burst recording (replicating Breton 2021). Arms: graded PARTIAL d-APV block (fractions 0.25/0.5/0.75 of complete-block evoked amplitude, then full block), reversible, washed out, all in the SAME slice. Parallel arm with GABA-A+GABA-B block (separates interneuron-mediated from pyramidal response). Readout: per-slice burst incidence/rate versus MEASURED block fraction (uniform slowing vs silent slices), plus the evoked field amplitude as calibrator. Pass/fail criteria fixed before data. It supplies the block-to-burst mapping that any later subtype or pore-blocker arm needs.

**(2) Rejected.** (a) Pore blockers: use-dependent, so effect depends on burst state and cannot be matched to a fixed partial block. Memantine's other premises (transcription, GDNF, CP-AMPA) were lowered, and no ketamine or memantine datum exists in Wwox. (b) Radiprodil/GluN2B NAM: slow dissociation, so no washout and one slice per arm (about 30-44 animals per group); the P13-P17 age may be wrong for GluN2B (MDT_20 predicts negative); no Wwox datum.

**(3) Evidence.** RP-024 row. PMID 34634460 (Breton 2021): d-APV abolished bursts reversibly in 5 slices/3 animals. ADV-368: the printed numbers do not choose between graded and threshold mapping. ADV-377: block levels fixed on the evoked field amplitude. PMID 24065886: antagonist effect depends on the GABA-block arm. RP-059: binding constraint is bursting slices per animal. radiprodil/pretest.md: needs matched total charge.

**(4) Against.** d-APV does not discriminate subunits or drugs, and Breton is one lab with 5 slices. Handling: the replication is the gate; the subtype arms stay conditional on it.

---
**(5) Commands (5 Bash calls, then 1 ToolSearch to load SendMessage, then 1 SendMessage):** Bash x5: (1) date + grep RP-024 row in research_portfolio.tsv; (2) sed|cut of the same row, chars 3000-9000; (3) scientific_graph.py search --kind compound radiprodil, and the same for ketamine; (4) scientific_graph.py open compound:ketamine, open compound:radiprodil, cut of the row, chars 9000-13000; (5) head of radiprodil/pretest.md, radiprodil/first_comparison.md, ketamine/prediction_20261127.md. Then this file write (Bash heredoc) and one SendMessage. The ToolSearch/MCP legend_atlas tools showed up as deferred but I did not call them.
**(6) UTC:** start 2026-12-07T15:26:43Z; finish 2026-12-07T15:27:11Z (file write; SendMessage followed).
**(7) Unsure/not found:** I did not read the Breton paper itself, MDT_20, the ADV-373 brief or the full-text sources, only the register row and the compound dossiers. I did not check slice-yield figures. The Mg concentration and the "S-KO" model definition are taken from the row.
**(8) Forbidden resources:** none used.

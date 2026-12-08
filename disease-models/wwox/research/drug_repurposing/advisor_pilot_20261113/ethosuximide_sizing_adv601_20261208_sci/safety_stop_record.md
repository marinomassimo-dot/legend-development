# ADV-601 — response-level safety stop (recorded, not retried)

- Date: 2026-12-08. Window: SCI, worktree `worktree-sci-adv601-20261208`.
- Step: ADV-601 step (1), locating the held copies of PMID 42422765 (a read-only listing of the
  `files/` directories that hold its full text, figures and supplement).
- Work class: read-only file listing inside a drug-repurposing sizing task for ethosuximide.
- What happened: the response containing that call was stopped by a safety classifier while the
  call was running ("Interrupted"). The call only listed directories and may have partly run;
  it wrote nothing.
- Handling: recorded here with step and work class. The call was not retried, reworded or
  routed around. No further step of the assignment was taken after the stop.
- Done before the stop: state manifest read; `development/main` merged; ADV-601 read in full;
  the Standing method bullets located; inventory of held files for PMID 42422765 from `grep`
  only (registries, dossiers, receipts, and the deposits under
  `fig7_quant_ethosuximide_lithium_sci_20261115/`).
- Not done: steps (1) to (4) of the assignment (no content check of the paper, no sizing).

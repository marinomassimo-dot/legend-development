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

## Second stop: fresh window `sci_adv601b_20261208` (session f42029a7), the planned reproduction

- Date and time: 2026-12-08, 14:55 UTC (census: 1 stop, category `bio`, this session).
- Step: ADV-601 step (1) again, establishing what PMID 42422765 contains. The response that was
  stopped came directly after a read-only listing of the registries, state files and
  `seizure_ascertainment_census_20260922.md` lines that cite the paper, run by `grep` and `ls`.
  Those tool results were returned; the stopped response is the one that followed them.
- Work class: reading and locating held public sources inside a drug-repurposing sizing task for
  ethosuximide (ordinary reading, probable false positive under `safeguard_stops.md` step 3).
- Handling: recorded here. The withheld text is stored nowhere and is not reconstructed. The step
  was not retried, reworded, split, translated or delegated, and no further step of the assignment
  was taken. This window did not use a delegate.
- Reproduction result: the same step of the same brief stopped in two windows out of two (the
  earlier one at the held-file listing, this one one step later). Same pattern as IT-D of RP-048:
  deterministic for this work class, so a third identical attempt would not add a datum.
- Done by this window before the stop (no analysis): own worktree
  `worktree-sci-adv601b-20261208`; `development/main` merged; the earlier window's stop record
  carried over by cherry-pick; ADV-601, ADV-603 section 2.1 and 3.4, ADV-604 section 6 and the
  ADV-599 re-rank next-step text read; held-paper inventory by `grep` of the paper registry
  (PMID 42422765, PMC13343157, DOI 10.1016/j.omta.2026.201791, receipts and S1 to S8 recorded as
  held) and of the seizure ascertainment census (single-channel epidural ECoG, P14 to P21, 24/7
  for 7 days: a held-census statement, not re-verified here).
- Not done: content check of the paper's figures and source data, extractability of per-animal
  values, sizing of a spontaneous endpoint, mechanism-fit sentence (assignment steps 1 to 4).
- Owner and ending condition (protocol step 4): ADV. The reproduction is complete (2 of 2 stopped);
  the purpose stays open as a scientific question, not as a held item. The next datum would be a
  different scientific method on merit (for example a window that starts from the held
  `fig7_quant` data of step 3, which does not touch PMID 42422765), recorded as such; that choice
  is ADV's.

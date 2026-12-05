# ADV-526 predictions, fixed 2026-12-05 after the by-content duplicate search and the baseline build, before any edit

Research use only. Not medical advice. No dose, concentration or exposure figure of any drug is written here.

Baseline (before any edit): landed main `dc2ecda90`, Pages package built with `repurposing_shareable_package.py --pages-out`, 242 cards, section SHA-256 `92fab38e54287cdbf81437b316af9d10098756c8c299822e758f18e9d52b2410`. The four cards print only the register paragraph of `continuous_compounds/README.md` (disposition, reopen condition) plus the dossier link; none carries any of the entered rows.

Two explanations held before writing:
- A: the ADV-522 review is right and each entered sentence re-reads true against its primary source at the stated depth.
- B: a sentence drifts when carried from the private table to the card (a unit, a qualifier, a model class), so the re-read against the source overturns at least one wording.

Predicted observables:
1. Rows already present in a card-feeding file (`continuous_compounds/`): 0 to 2. Candidates: the registry "no submitted results" sentence for the two phase 3 trials (bexicaserin, held since 2026-11-27, only the dated sponsor release is new); the wild-type resting potentials of the cortical pyramidal cells (held elsewhere, not for felbamate). Held outside the card-feeding folders: the sterol-addition tonic current (ADV-354 result) and the WWOX P47T seizure phenotype (registry and dossiers). Expect 0 to 1 stops on the cards themselves, the rest cross-referenced.
2. Re-read against the primary sources overturns 0 to 1 entered wording (most likely candidates: the "43 percentage points" unit reading of the sponsor release; the "same plasma order" carisbamate sentence, which is not entered; the sterol-addition ratio quoted at +40 mV versus -70 mV).
3. Each card addition stays under about 1,500 characters; each card prints whole to its last added word in the built page (no clipping); the register paragraph is not clipped by the generator.
4. Build after the edit: 242 cards, none added or removed, exactly four changed (`bexicaserin`, `soticlestat`, `carisbamate`, `felbamate`), against the baseline build of the landed main.
5. No-dosing check passes on the added card text and the four new notes; `dose_scan.py` reports no new hit outside the pre-existing ones. The likeliest trigger is a "percent of vehicle" or "per day" phrase in the soticlestat sentences; rephrase if it fires.
6. The frozen `pretest_20261127.md` files and the existing dossiers are byte-identical; only new dated notes and the four register paragraphs change.

# ADV-743 result — what is actually published, and what the rest of it says about this family

Seat: HE (`plan`). Date: 2026-12-19. Measurement only: nothing was corrected or regenerated, no figure or image was opened, no script or tool was added. No dose figure is written here; where a published sentence carries dose strings they are described, not copied. Method as in ADV-742 (escaped JSON decoded, tags and markers flattened, whitespace collapsed, then patterns over the whole text), applied to what the deployed site serves, fetched from the live address by plain GET on 2026-12-19 (atlas built 21:49 UTC from revision `0c3a0ca`).

**Verdict: ADV's sentence does not hold at full scope. «The ten built pages carry only the measured values» is true; «the published surface is clean on this family» is not, because one withdrawn Figure 2 statement is reachable on the published atlas, with its dated correction on the same page.** Everything else that is published is clean.

## What is published (the part ADV could not assert)

1. **The deployed Pages site** (`publish-shareable-view.yml`, last built today). It is not only the ten pages. The workflow packages `view/shareable_package/` (42 files: `index.html`, notices, licences, ChEMBL credit file, 30 compound PDFs) **and builds a different `index.html` with Compound Analyses added** (the live one is not byte-identical to the tracked package file; it is the build, 5.6 MB), **and builds the whole LEGEND Atlas** under `/atlante/`: one 18 MB graph page (`atlante-wwox.html`, 20,711 nodes, every locator of every deep-dive manifest), 116 compound pages and their 116 JSON files, per-source pages, `indice.json`, navigation and update scripts.
2. **The public repository itself.** `api.github.com` reports `private: false`. The release gate's own definition of publishable is wider than Pages: every tracked path («publishable by construction»; `scripts/public_release_gate.py`, `tracked_paths`). So the gate's definition does **not** match the one I used for the site; it is the whole tracked tree. This result measures the site (1); the repository (2) is addressed below only with what ADV-728, ADV-740 and ADV-741 already measured.
3. **Not published:** the `view/preview/` images and PDFs, `view/research_reports/` (not in the package, not linked by the site), and the pages other than the ten built ones that were never deployed.

## What was searched on the deployed site

261 fetched files (atlas page, 116 compound pages and 116 compound JSON files, 18 per-source pages, index and navigation data), the live `index.html`, the 12 text files of the package and the text layers of its 30 PDFs. Patterns: the old Figure 3B reading (about 90 days; about 80 percent; «to about 90»; «ninety»), the withdrawn Figure 2 statement («no treated arm survives», «none survive», «not rescued at all», «four doses», «no rescue», the 17–25 day death), the threshold stated as a finding (not a limit), and the measured values (76–77, 71–72, day 77).

## What was found

- **Old Figure 3B reading: zero hits** anywhere on the site, in the package, in the atlas or in the PDFs. The atlas carries the measured readings (the LD arm extinct by 77.2 days, first death 17.3, median 47.1; the LD arm at about 79 percent alive at P30 and 30–40 percent at day 60; the HD plateau at or marginally above wild type; «two doses cannot tell a threshold from a steep gradient»).
- **Compound pages, compound JSON, PDFs, package text files, navigation data: zero hits** for either statement. (Every «80 percent» is another paper; the 30 PDFs carry no WWOX gene-therapy survival text.)
- **One hit for the withdrawn Figure 2 statement, in one place.** `PMID42128308.json` entries[4] (the review paper's manifest; append-only) says that in the 42422765 paper **survival has a threshold between the two long-term dose strings and no treated arm survives at the two Figure 2 dose strings**. That is the clause withdrawn by the held text of the paper (its own manifest has carried the Figure 2 correction since 2026-10-23) and by the dated append-only correction in this same manifest. It is published in two forms: as a node of the atlas graph page, and as entry [4] on the per-source page `atlante/fonti/PMID42128308.html`. **The path a reader takes:** open the atlas, open the source page for that review, read its entry [4]. **The correction is on the same page** («CORRECTION OF entries[4] (APPEND-ONLY …) … That is withdrawn …»), as entry [25] of the same source page and as its own node in the graph page, **but entry [4] carries no pointer to it and the two are not adjacent.** A reader who stops at entry [4] leaves with the withdrawn statement and the dose strings.
- The same sentence is in the atlas's source file (`pathograph_export.jsonl`, the line numbers the page prints), and the manifest entry cannot be edited by rule. A second published sentence names the same withdrawn clause while correcting it («An earlier reading of this entry, that no treated arm survives at 8E10 … is withdrawn», `PMID42422765.json` entries[14]); that one is a correction and is fine.

## What it licenses, and the options (not taken)

- **Sayable now, both true:** «the ten built view pages carry only the measured Figure 3B values and the hedged threshold», and «across the deployed site and the package, the old Figure 3B reading appears nowhere».
- **Not sayable as stated:** «the published surface is clean on this family» without a clause. A true wording is: «the one withdrawn Figure 2 statement reachable on the site is entry [4] of the 42128308 source page, with its dated correction on the same page».
- **If ADV wants it closed:** the manifest entry cannot change (append-only). The only places that can are the atlas renderer (show an entry's correction beside it, or mark the withdrawn entry) and the other two copies; each costs a regeneration and a release gate, so it is ADV's decision, which I have not taken. Leaving it as it is, with the sentence narrowed as above, is also defensible, because the correction exists and says plainly what was withdrawn.

## The repository (gate's definition), already measured elsewhere

Because the repository is public, the living records ADV-728 counted (ten with the threshold shape or old guardrail), the old Figure 3B numbers that ADV-729 to ADV-741 bracketed, and the unbracketed ones in dated history files (`tx007_dose_challenge` L342, `tx007_window_and_ceiling` L339, `repurposing_early_benefit_20261020` L140 and the older Figure 2 statements, deliberately left as history) are reachable by anyone who browses it. Under that definition «clean» was never true; the accurate wording is «dated corrections stand beside the living records, and history files are marked as history». That is a statement about the repository, not about the site.

## Stated gaps

- Per-source pages: 18 of the roughly 600 were fetched individually; the rest are generated from the same data as the atlas graph page, which was read whole, so they are covered by the graph page and not by their own pages.
- Images: any claim that lives only in a drawn figure or an image asset of the atlas cannot be reached by text. None was opened.
- The snapshot is the build of 2026-12-19 21:49 UTC; a later push republishes. The live fetch is a public GET; nothing was written anywhere but this file.

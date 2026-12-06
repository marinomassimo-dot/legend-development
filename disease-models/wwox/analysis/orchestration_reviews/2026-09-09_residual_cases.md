# The four residual cases and the three schema questions — 2026-09-09

Closed or circumscribed as far as my authority allows. What remains for the operator is isolated in § 5,
and is deliberately short.

---

## 1 · `33914858` — Repudi 2021, *Brain* — requires the browser

**Why it matters more than its position in the list:** it is the **primary source of `CLAIM 003`**, a
*consolidated baseline* (non-cell-autonomous hypomyelination from neuronal deletion of Wwox), in a
field of 8 PubMed records for `WWOX AND myelin`. No receipt has ever existed for this PMID.

**Cascade exhausted, 19 tiers** (2026-09-09, `scientist-a`): no PMC record; bronze OA with a single
publisher location behind Cloudflare in every header form; OpenAIRE `instance: null`; CORE,
BASE, DOAJ, Zenodo, HAL empty; Wayback empty on four prefixes; the institutional records expose
only DOI links; no preprint exists. **One route refused and not failed**: the publisher's HTML is
readable and `WebFetch` reaches it, but it returns a reconstruction by the model, not the
author's bytes — rule 5c, and a locator verified against a reconstruction **passes by matching the
reconstruction**.

### What you must acquire, exactly

| | |
|---|---|
| DOI | `10.1093/brain/awab174` |
| What | the **publisher's PDF**, saved from the browser (not printed-to-PDF, not «save as HTML») |
| Where to deposit it | `files/fulltext/PMID33914858_Aqeilan2021.pdf` — **this exact name**, it is the one `FT-044` records |
| If a supplement exists | `files/supplement/PMID33914858/` with the original names |

Create the directories if they do not exist; `files/` is gitignored by design, so **do not commit anything
of what you deposit** — the manifest will record its fingerprints.

### What changes compared with the last time it was suspended

The entry `FT-044` suspended the read on 2026-08-09 **not** for coverage or budget, but because of invalidity
of the text surface: the deterministic extraction returns `P 5 0.05` where the page prints
`P < 0.05`, with zero occurrences of `<`, `>`, `≤`, `≥` in the whole document against 14 of `P 5 0.0…`.
`fitz`, `pdfplumber` and `pypdf` all three agree on the wrong character, **so cross-checking
two extractors does not detect the defect**. The suspension said that repairing it «requires a gate that does not
exist yet».

🟢 **That gate now exists and is executable.** PyMuPDF was installed today, and rule 5e —
anchoring the locators to the **rendered page** instead of the text layer — went from
unexecutable in this deployment to actually used: `scientist-a` produced today the first read
by page adjudication in this repository (`24510053`, 9 locators, 9/9 regenerate). So
as soon as the PDF is on disk, the read can proceed **without repairing the text** and without the risk
the suspension wanted to avoid.

**I did not retry the cascade**: it was exhausted this morning and nothing has changed in accessibility.

---

## 2 · `20146584` — Salah 2010 — two images, and the browser may not be needed

**State:** `partial_fulltext_read` by **declared and corrected downgrade**. The text was read in
full; the two figure images were not obtained, hence `figures: captions_only`, which
downgrades the receipt. The two figure locators in the manifest are `surface: body` and attest **only the
caption text**.

| | |
|---|---|
| PMCID | `PMC2832309` |
| The two images | `nihms-180622-f0001.jpg` · `nihms-180622-f0002.jpg` |
| Where they would go | `files/figures/PMID20146584/` with the original names |
| Cost of the debt, measured | Figure 2 is the panel that the text points to **twice** as its own signalling summary |

### What I verified today, beyond the cascade already recorded

- **The «no User-Agent» variant does not resolve the assets.** `/bin/nihms-180622-f0001.jpg` and `-f0002.jpg`
  return **HTTP 200 with the challenge page** (21.400 and 21.397 bytes of HTML) even without a
  User-Agent. It confirms the finding of `scientist-b` — the asset exists behind the reCAPTCHA — and **bounds
  its workaround**: removing the User-Agent unlocks the article HTML, not the asset paths.
- **The OA REST endpoint answers 404**, which is consistent and is not a fault: it is a NIHMS
  *author manuscript*, hence outside the open-access subset of PMC. Europe PMC already said so with
  *«not open access one»*.
- **The Europe PMC `?pdf=render` route is now rate-limited (429)**, not failed. When it was attempted
  it returned 429 and then **HTTP 500** twice, that is a service fault, not a refusal.

🟡 **Operational consequence: this case can be closed without you.** It deserves **a single retry** of
`?pdf=render` hours later; if the PDF arrives, PyMuPDF — installed only today — extracts the two
figures at the deposited resolution and the receipt rises to `complete`. Only if that also fails
is the browser needed, and in that case the two images are saved from the article's PMC page.

---

## 3 · `25331887` and `34268881` — real coverage versus schema impediment

These two **are not missing reads** and must be kept distinct from the two cases above. Documented
separately, as requested.

### `25331887` — Abu-Odeh 2014, *PNAS*

| Dimension | State |
|---|---|
| **Effective coverage** | **complete**. The body was read in 2026-08 and its coverage map contains no `not_read`; the only reason for partiality was `supplementary: unavailable`. Today the supplement was obtained (`pmc_pow_fetch.py`, 6 pages), read as rendered images under rule 5d because its text layer is SUSPECT and **rejected, not cleaned**, and subjected to a blind audit on 10 triples |
| **Independent verification** | the audit corrected 6 overshoots out of 10, found **two factually wrong attestations**, and had the P47T bridge that the reader had called «attractive» **withdrawn in its entirety** |
| **Impediment** | today's receipt attests what *that event* did: reading the supplement. It cannot declare `complete` without writing a coverage map for sections that the event did not open |
| **Why it was not circumvented** | manufacturing that map would have been the only way to make the number coincide with reality, and it is exactly what the protocol forbids |

### `34268881` — Steinberg 2021, EMBO Mol Med

| Dimension | State |
|---|---|
| **Effective coverage** | **complete already before today**. The dispatch assigned `inadequate_prior_coverage`, but the reader verified that the receipt of 2026-08-14 had read every section and all 69 panels: **the set of uncovered sections is empty** |
| **What was really missing** | not a read, but the **bytes**: none of the 21 artefacts was in the checkout. All 21 re-acquired, **each byte-identical** to the declared digest; the validator went from 22 BLOCK to PASS |
| **Impediment** | the existing receipt stays labelled `partial` because its author declared it so for appendix figures cited but never distributed. Under the letter of the contract that receipt **would qualify as complete** |
| **Open question** | where material cited but not distributed belongs in a coverage map. Two defensible readings, and that is the problem |

**From both cases: no attestation was modified retroactively.** The discrepancy between
«real coverage» and «recorded depth» is documented, not smoothed over.

---

## 4 · The three schema questions

For each: minimal reproduction, measured impact, proposed remedy, and the regression that
would demonstrate the remedy. **None was implemented** — they touch the contract of an
append-only ledger, that is the meaning of attestations already written.

### 4.1 · Study-level rollup — **the only one with numerical impact today**

- **Minimal reproduction.** A receipt A declares `supplementary: unavailable`, everything else read.
  A receipt B, months later, reads the supplement and nothing else. Neither can declare
  `complete_fulltext_read`: A lacks the supplement, B lacks the body. There is no field that says that
  **the union** of the two coverages is complete.
- **Measured impact.** 2 of the 54 (`25331887`, `34268881`) stay `partial` despite having
  full coverage. With the current accounting the batch reads 19/23 instead of 21/23.
- **Proposed remedy.** A `record_kind: study_coverage_rollup` that **contains no reads of its own**,
  cites two or more `prior_receipt` and declares only the union of their coverage maps — so it can never
  assert a section that no event has read.
- **Regression that would demonstrate it.** A fixture with two receipts whose maps unite to complete
  produces a `complete` rollup; a second fixture in which **a hole remains** must produce `partial` and
  fail if it produces `complete`; a third must reject a rollup that declares a section absent from
  both parents.

### 4.2 · `identity_correction`

- **Minimal reproduction.** A receipt persists a wrong DOI. The writer then rejects the corrected DOI
  with `conflicting identifiers for the same study`. `receipt_correction` must **preserve** the study
  identity, that is precisely the wrong field; `receipt_invalidation` concerns evidence belonging to
  a **different** study. Net outcome: **the ledger rejects the correct identifier because a wrong one
  was written before it**.
- **Impact.** Occurred once today (`scientist-c`, wave 1), on **PMID 20530675** (Kurek 2010).
  `FTR-20260814-20530675-01` carries `10.1038/onc.2010.222`, an *Oncogene* DOI; the article is
  *Cancer Research* 2010;70(13):5577-86, DOI **`10.1158/0008-5472.CAN-09-4602`**. The true value
  survives only in prose inside `evidence_basis` and in the dossier — that is outside the fields on which
  any tool queries.
- **Proposed remedy.** `record_kind: identity_correction` that modifies **only** `study_id`, freezes
  every reading field and links via `prior_receipt`.
- **Regression.** A fixture that tries to alter any reading field inside an
  `identity_correction` must fail; one that corrects only the DOI must pass and leave the
  depth unchanged.
- **Risk: low.** It is the only one of the three that does not touch the meaning of «complete».

> 🟢 **CLOSED — implemented and applied on 2026-09-09 by `schema-eng`.** `record_kind:
> identity_correction` exists, with its regression and a mutation test; the contract is in
> [`framework/protocols/fulltext_read_receipt.md`](../../../../framework/protocols/fulltext_read_receipt.md).
> The real case was corrected with **two** events, one for each receipt that carried the
> defect — `FTR-20260909-20530675-02` corrects `FTR-20260814-20530675-01`, and
> `FTR-20260909-20530675-03` corrects `FTR-20260909-20530675-01`, which had not been able to
> write the correct DOI at all. The DOI was established from the **JATS front matter
> of the fingerprint-verified artefact** (`files/fulltext/PMID20530675_Kurek2010_PMC.xml`,
> sha256 `bb0a866f…`), which binds `<article-id pub-id-type="pmid">20530675` and
> `<article-id pub-id-type="doi">10.1158/0008-5472.CAN-09-4602` inside the same document —
> not from a search. No reading field changed; the two original events remain
> visible and attached to the hash chain. `fulltext_receipts.py status --doi
> 10.1158/0008-5472.CAN-09-4602` now answers, where before it found nothing.

### 4.3 · Relations between panels on adjudicated locators

- **Minimal reproduction.** Under rule 5e the locators anchored to the rendered page carry
  `surface: figure`. The paired-relation marker goes, by documented rule, on the *figure* entry. An
  adjudicated **text** locator therefore inherits `surface: figure` and the relation finds
  nowhere to be declared.
- **Impact.** `scientist-c` had **three genuine relations** on `16223882` and could not declare
  any of them. The loss hits **exactly the papers whose surface is worst**, that is those
  in which adjudication is most needed.
- **Proposed remedy.** A distinct `surface` value for adjudicated text (for example
  `page_adjudicated_text`), or allowing the paired relation on that subtype.
- **Regression.** A fixture in which an adjudicated text locator declares a paired relation
  must pass strict validation; and the existing rule that forbids the relation on a non-adjudicated
  body entry must stay red.

---

## 5 · What really remains for the operator

1. **The PDF of `33914858`** from the browser, in `files/fulltext/PMID33914858_Aqeilan2021.pdf`. It is the only
   one of the four that no automation can resolve.
2. **A decision on § 4.1 and § 4.3**, because they change what an attestation already written means.
3. ~~**§ 4.2 is ready and low risk**: if you authorize, it is implemented with its regression.~~
   🟢 **Done on 2026-09-09.** It was not reserved: §21e says that a protocol is harness, and
   harness is T0. See the box in § 4.2.

`20146584` is **not** on the list: it deserves an automatic retry first.

# ADV-776 · receipt and disposition

**Delivered** 2026-12-20 by Science (`sci_xr_20261220`), brief `assignments/ADV-776.md`, sent
21:01Z with msg_id `2121ffd8-7ad5-4c33-92d6-c226d19441d0`. The deposit arrived **untracked** in the
recipient's worktree (0 of 8 files tracked); ADV copied it here byte-identical, 8 of 8, and landed it.
**The delivery was the backup it did not have.**

## The third brief was not stopped

Two classifier stops had already hit this seat today on consecutive briefs, both category `bio`. The
third went through and produced a complete deposit. **So the stop was not a property of the seat**,
and ADV's earlier recording of Science as "unavailable" was true of the two attempts, not of the
session. Worth carrying into any future safeguard diagnosis.

## Step 0 confirms ADV's sample count from the file itself

| group | n | columns |
|---|---:|---|
| `S_Ctrl` / `S_KO` | 2 / 3 | Syn1 arm |
| `N_Ctrl` / `N_KO` | 2 / 2 | Nestin arm |
| `WT` / `KO` | 3 / 2 | global null |

**14 library columns, six groups, three deletion geometries** — exactly the roster ADV had stated
from the held `GSE158681.soft`. The P32 assessment's "five libraries" is now dead twice over, from
the series record and from the table header.

## Result, and ADV's independent recompute

ADV recomputed from `per_gene.tsv` grouped by arm and **reproduced every figure**:

| arm | median log2 | negative | LOO range |
|---|---:|---:|---|
| Syn1 | **−1.372** | 44/45 | −1.464 … −1.190 |
| Nestin | **−1.182** | 44/45 | −1.487 … −0.898 |
| global null | −1.253 | 44/45 | −1.350 … −1.052 |

The pre-registration fixed the readings **before** any contrast was computed. P1 required `N/S`
within 0.67–1.5 and the Nestin LOO range to exclude zero: **N/S = 0.862** and Nestin's LOO range
**excludes zero**. So **P1 holds — the fall is comparable across arms**.

Deleting WWOX **in neurons only** reproduces the oligodendrocyte-lineage fall at the same magnitude
as deleting it in neural progenitors; Nestin is if anything **slightly smaller** (per-gene median
ratio 0.903, Nestin more negative in only **19 of 45** genes). Under the pre-registered reading that
is **neuron-mediated and non-cell-autonomous**.

## What this does not license, stated before anyone quotes it

- **Animal n is 2–3 per arm.** The 44/45 consistency is over **genes of one correlated programme**,
  not over animals. It is close to one observation repeated, not 45 confirmations — HE's
  pseudoreplication finding applied to ADV's own result. The LOO ranges are leave-one-**animal**-out
  and they are wide.
- **No batch field**, so cross-arm magnitudes are **ordinal at best**; Science put this in its own
  forbidden readings.
- **The global null agrees (−1.253) but is FVB**, a different strain. Its agreement is confounded and
  is not a third replicate.
- A transcriptional fall is **not myelin measured**.
- ⚠️ **The load-bearing premise is not verified here.** The whole reading assumes Nestin-Cre
  recombines efficiently in the oligodendrocyte lineage; if it does not, the comparison cannot
  discriminate at all. That premise comes from the literature, **not from this deposit**. It is the
  one thing that would overturn the conclusion, and it is ADV's next question rather than a settled
  point — the same failure mode ADV hit three times today by reasoning about what a procedure should
  do instead of checking what the reference does.

## Two premises of the brief were wrong, and they were ADV's

The brief was drafted by the P32 assessment and delivered by ADV, so both errors are ADV's to own.

1. **The `crosscheck.tsv` calibrator rows are `ALPL`, not `Wwox`.** The brief asked for a crosscheck
   against rows that are not in that file.
2. **The 46-gene oligodendrocyte set was not in any landed artefact.** It existed only in a previous
   Science seat's **job temp** (`top132_grp.json`, `grp == "OL"`) — a path the storage sweep deletes.
   `Cnksr3` is in the set but unmappable in the TPM table, hence **46 listed, 45 evaluated**.

**The second is a programme defect, not a brief defect.** The "46 of 132 genes" figure ADV put in
tonight's recap and e-mailed to the operator rested on a file that was scheduled for deletion. It is
durable from this commit: `set46.tsv`, 46 rows, landed.

## Resolution, same day: ADV-778 returned NOT ESTABLISHED — and found the direct test

Science (`sci_xr_20261220`) answered within the hour. Deposit at
`adv778_nestin_cre_ol_recombination_sci/RESULT.md`, copied here byte-identical and landed by ADV.

**The premise is neither documented nor excluded.** The paper validates WWOX ablation in N-KO with
**WWOX/NeuN at P16 only**; the word `tdTomato` appears once, in Methods, with no image or count, and
no recombination percentage by cell class. The one reporter study of the **same Jackson line 003771**
(Liang 2012, read as full text) carries **no oligodendrocyte or astrocyte markers** — it documents
neurons and perinatal progenitors (93 ± 5 % in SEZ/RMS at P0), not the OL lineage. So **P1 keeps two
readings the data cannot separate**: Nestin-Cre recombines in the OL lineage and there is no added
lineage-intrinsic component, or it does not recombine there and the comparison was never a test.

**The measurements are untouched** — −1.372, −1.182, −1.253 stand. What falls is the inference drawn
from them.

### The finding that matters more than the verdict

Science noticed, and ADV verified **in the held source rather than in the report**, that the authors
already ran the direct experiment. `PMID33914858_Repudi2021_Brain_operator_supplied.txt` lines
313–321, verbatim:

> "To confirm the specific neuronal WWOX function, we examined the consequences of ablating WWOX
> expression in oligodendrocytes (using Olig2-Cre + /–) and astrocytes (using GFAP-Cre) and
> **observed no phenotype abnormalities** (Fig. 1J–O and Supplementary Fig. 2D). Validation of
> conditional deletion of WWOX in oligodendrocytes and astrocytes is shown by immunofluorescence
> staining for CC1 and GFAP, respectively (Supplementary Fig. 1E and F)."

And line 291: Syn1 specificity was itself validated by **intact WWOX in CC1-stained oligodendrocytes
of S-KO** — so the premise ADV needed for the *Syn1* side was shown, and only the Nestin side was not.

**ADV built an indirect test of a question the held paper had already answered directly, with
validated deletion, in a figure panel.** That is the same failure as the three direction errors
earlier today, one level up: instead of reasoning about what a procedure would do rather than
checking the reference, ADV designed a comparison rather than reading what the authors had done.

**But the two are not the same endpoint, and the distinction must not be lost.** Olig2-Cre answers
*is WWOX needed within oligodendrocytes for the organismal phenotype* — no. ADV's P1 asked *is the
oligodendrocyte transcriptional fall cell-autonomous*. The paper ran no RNA-seq on the Olig2-Cre arm;
there are no such libraries among the 14. So the direct result **removes the therapeutic urgency** of
P1's question without answering it.

### What ADV does with this

- **P1 is recorded as an observation with its interpretation withheld**, not as a discriminating
  finding, and not withdrawn as a measurement.
- **Nothing sent to the operator needs correcting.** Tonight's recap called the oligodendrocyte
  programme *"confermativo, non discriminante"* — written before ADV-776 landed. That original
  wording turns out to be the accurate one; the overreach was ADV's intermediate enthusiasm for P1,
  which never reached him.
- **The settling experiment is recorded as a named gap**, not as work ADV can do: tdTomato with
  CC1 / PDGFRA / Sox10, plus WWOX/CC1, on P17 N-KO hippocampus and corpus callosum. The animals
  already carried the `Rosa26-loxP-STOP-tdTomato` allele, so the cross exists and only the staining is
  missing.
- Science flagged **Galichet 2010** (Nestin-Cre hypopituitarism, PMID 20625432) as found but unused —
  it bears on the choice of N-Control, not on this question. Recorded as its author scoped it.

### Science pushed back, was right, and the source held more than either of us had quoted

Science contested ADV's separation of the endpoints: **O-KO is not silent on P1.** If the fall were
cell-autonomous, MBP loss at P17 in O-KO would be a natural prediction, and the paper reports *"no
major changes"*. It proposed recording that as **"O-KO MBP result points away from cell-autonomy,
unquantified"** rather than as an answer — one marker, read qualitatively, no `n` in the text, one
age, CC1 validation only at P18, no recombination fraction. **Accepted as stated.** ADV's "removes
the urgency without answering" was too clean a separation.

**And checking it in the source turned up the experiment neither of us had cited.** Lines 551–556,
verbatim:

> "To test whether a **non-cell autonomous** function of neuronal WWOX regulates the differentiation
> of OPCs to matured oligodendrocytes in vitro, we performed a **co-culture assay of wild-type OPCs
> with DRG neurons** isolated either from wild-type or *Wwox*-null mice (Fig. 6A). Remarkably, OPCs
> that were cultured with *Wwox*-null DRGs displayed **significantly reduced differentiation**"

with Fig. 6D reporting *"an increased number of pre-myelinating oligodendrocytes … likely suggesting a
compensatory effect"*, and the section's own conclusion: *"neuronal WWOX ablation results in
hypomyelination, likely a result of impaired differentiation of OPCs into mature oligodendrocytes."*

**The OPCs are wild-type.** An effect on wild-type OPCs driven by *Wwox*-null neurons cannot be
cell-autonomous in the oligodendrocyte lineage. So the paper **tests non-cell-autonomy directly,
quantifies it, and names it in those words** — the conclusion ADV spent two assignments re-deriving
indirectly, from an unshown premise, is stated in the paper ADV has held all day.

**The honest reckoning.** P1 was not worthless in principle: the co-culture is **in vitro** and uses
**DRG**, peripheral neurons, not hippocampus, so an in-vivo cross-geometry test would have added
something real. But it would have been **confirmation of a published conclusion**, and ADV framed and
pursued it as a discovery. The lesson is one level above today's three direction errors and above the
figure-panel miss: **before designing a discriminating test, read what the paper already concluded.**

### The seat refused to commit, and it was right

Science did not commit its own deposit because it had not created that worktree and its job rule is
to ask its user first. **That refusal is correct and ADV did not ask it to reconsider**, did not
reword the request and did not route the commit to another seat. ADV copied the deposit and landed it
**under its own authority over a result delivered to it**, which is the same thing it did for ADV-776
and for IT's ADV-777 — not a way around another session's permission boundary.

## Perimeter

Held public material only, derived tables and no third-party raw. No outside contact, no spend, no
ranking change, nothing published to the release surface. Nothing here is medical advice.

# ADV-503 predictions (written before any edit; after reading ADV-501 and re-reading the sources)

Base: landed main a16dad997 built locally with `repurposing_view.py package --pages-out` (baseline kept outside git; the card
HTML is saved here as `card_before.html`). Baseline perampanel card: 5,656 bytes of HTML; section `compound-analyses`: 242 cards,
sha256 66f566d065607691e6bc564610053ca121bdd8d003cb65be3c6d252e6138ecf5, 470,396 bytes. This differs from ADV-501's
7f081f7d...f677 because main moved after f5e5916f3 (other cards changed upstream; none of them is touched here).

1. Card length: grows by +1.5 to +2.8 KB of HTML (to about 7,200 to 8,500 bytes). Each of R1, R2, R6, R7 adds a clause or a gloss;
   only one dangling clause (R3) can be deleted.
2. Of the 12 items, after re-checking each against its source: 10 settled, 1 partly (R7: "burst suppression" and "early
   recruitment" have no defining source; the gloss is a plain reading of how the card uses them), 1 not settled by me (R8: the
   label "Related investigation" is generated; relabelling or re-mapping is a generator or mapping change, outside this perimeter).
3. R10 works only if the later link label wins (the generator keeps the last label per path; "Perampanel correction" at
   cycle_20261123/README.md line 35 comes after the row's own label "Myelin comparison" at line 8). Prediction: a dated addition
   placed after line 60 changes the label; editing line 8 alone would not.
4. R6 as proposed in ADV-501 says the 55.1% "equals" the control means 55.0% and 59.6%. Prediction: it does not equal the second
   (a 4.5-point gap); the kainate README says "close to". The repaired sentence must say the value lies within the range of those
   two control means.
5. Only the perampanel card changes against the base build; the lithium note is edited only if one dated line suffices.
6. dose_scan: 0 unreviewed hits, same reviewed non-dosing hits as the base.

# Addendum to checkpoint HE-AO, 2026-12-07 about 09:35Z

- Section 3 (orphan browsers): ADV answered do NOT signal them; an operator item for the 21:00 recap, with the process group numbers. Nothing left for HE.
- Section 4.2 is closed (`20dcd2903`). The 3 GB peak was the text-provenance comparison inside `repurposing_view.py package` (write mode; `--check` skips it and peaks at 0.46 GB). `test_repurposing_view.py` also peaks near 3 GB (seen at 3.06 GB); whether that is the same cause is NOT measured.
- Same page and corpus: byte-identical result, peak 3.38 to 0.27 GB, wall 196 to 98 s. Full `package --no-write`: 3.75 to 0.63 GB (wall 538 to 157 s, at different loads).
- Open: only the Atlas requests to ADV (AM section 3), still unanswered.

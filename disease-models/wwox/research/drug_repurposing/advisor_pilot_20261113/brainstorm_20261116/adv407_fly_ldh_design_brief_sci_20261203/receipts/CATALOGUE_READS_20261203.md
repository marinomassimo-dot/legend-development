# Stock-catalogue reads for ADV-407 (SCI, 2026-12-03, 21:53Z to 21:58Z)

Public reads only; nothing ordered; no account, no login, no contact; one read per record. Raw responses are kept outside git in `files/adv407_stock_catalogue_raw_sci_20261203/` (sha-256 list: `raw_files_sha256.txt`).

## BDSC (Bloomington Drosophila Stock Center, bdsc.indiana.edu)

- First tries: the guessed static page `/stocks/rnai/trip/51747.html` and `/Home/Search?presearch=51747` returned HTTP 200 as generic shells (the stock grid is filled by JavaScript; the first had no stock record, the second said "Your search did not return any records" before the grid loaded). No refusal, no 403, no challenge page was met (the 2026-11-10 IT41 reading had met a 403 on a different address; not repeated today).
- The shell page names its own read endpoint (`/Home/GetSearchResults`, the grid's "Refresh" link) and the detail endpoint (`/Home/GetDetails/<id>`). A GET returned 404; the same call as the page's script makes it (a POST with the search string) returned JSON. These are the endpoints the page's own script calls for any visitor; no authentication was involved and nothing was bypassed.
- Records read (stock number: genotype as listed; what the detail says):
  - 51747: y1 v1; P{TRiP.HMC03298}attP2; RNAi of Wwox (FBgn0031972), VALIUM20, 3L 68A4; reference Perkins 2015.
  - 33640: y1 v1; P{TRiP.HMS00039}attP2; RNAi of Ldh (FBgn0001258), VALIUM20, 3L 68A4.
  - 44546: y1 v1; P{TRiP.HMC02942}attP40; RNAi of Wwox, VALIUM20, 2L 25C6; attP40 lies within Msp300.
  - 8622: y1 w67c23; P{CaryP}attP2; attP docking site, no hairpin.
  - 35785: y1 sc* v1 sev21; P{VALIUM20-mCherry.RNAi}attP2; RNAi of mCherry.
  - 8530: y1 w1118; P{UAS-lacZ.Exel}3; the search result carries the notice "Restricted use - Exelixis".
  - 458: P{GawB}elav[C155]; GAL4 in neurons from embryonic stage 12; X chromosome.
  - 33773: y1 w1118; P{UAS-APP.Abeta42.E693G.VTR}4; chromosome 2. 33774: w1118; insertion 8 (the third-chromosome stock).
  - Wwox search (substring, 10 records): deficiencies 9502, 9618, 9619, 9709; RNAi 44546 and 51747; CRISPRa guide 77229 (TOE.GS01042, attP40); gene-trap 84884 (Wwox[CR01347-TG4.2]); UAS-hWWOX.HA 94847; knock-in deletion allele 607785 (Wwox[CR71754-KO-kG4], "deletion of some or most of the Wwox coding sequence", "GAL4 expression was not assessed at time of donation", added 2026-08-10).
  - Searches for BL18783 and f04545: 0 records ("This may be because the stock is unavailable").
  - Ldh search (substring, 80 records): TRiP lines whose detail names Ldh as target: 33640 only; 34989, 51820, 80422 name Aldh or Aldh-III; 62266 names CG8665; 64492 names CG9629. Alleles Ldh[16] and Ldh[17] (94698, 94699), UAS-Ldh.L (605335), MiMIC 56675 are listed; their strength is not stated.
  - Luciferase and mCherry searches: neutral hairpins at attP2: 35785 (mCherry, VALIUM20), 35788 (UAS-LUC.VALIUM10).

## VDRC (Vienna Drosophila Resource Center, stockcenter.vdrc.at)

Three addresses tried (two product-page addresses for v22536 and v108350, one keyword-search address for Wwox): all returned HTTP 200 and the same 68,812-byte generic home page (identical md5), with no product or search content. No refusal, no challenge page; the store appears to need a session or JavaScript to show a record. **No VDRC record was read.** Route stopped after those three tries (no cookie handling, no other route).

## FlyBase

Not read in this window (IT41 on 2026-11-10 found an empty search shell; the BDSC detail records carry the FlyBase gene and insertion identifiers used in the brief).

## Not done

No stock was ordered, no catalogue account created, no message sent to any centre or laboratory.

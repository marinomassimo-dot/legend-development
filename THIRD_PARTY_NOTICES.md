# Third-party notices

The repository-level `LICENSE` applies only to material for which the repository
authors hold the necessary rights. Third-party datasets, models, database
records, and derived assets remain subject to their original terms.

## Coverage and publication status

| Source | Licence / reuse basis | Status in this repository |
|---|---|---|
| NCBI PubMed | Public bibliographic service; linked abstracts/articles retain source-specific rights | MIXED — bibliographic facts only are shipped; no abstracts or full texts |
| AlphaFold DB | CC BY 4.0 | PUBLIC |
| NCBI ClinVar | Public distribution with requested attribution and NCBI disclaimer | PUBLIC |
| GTEx | Open aggregate data plus controlled-access components | MIXED — only public aggregates authorised |
| Meta FAIR ESM-2 | MIT | PUBLIC |
| ThermoMPNN | MIT | PUBLIC |
| Monarch Initiative / Monarch KG | BSD-3-Clause application code; source-specific terms for integrated KG data | MIXED — citation/interoperability only |
| DisMech | BSD-3-Clause declared by the public repository | PUBLIC — citation/audit only |
| Drug-repurposing module sources (DGIdb claim sources, ChEMBL, Guide to PHARMACOLOGY, ClinPGx, openFDA, MATRIX drug list, UniChem, others) | per source; see `DATA_SOURCES.md` and `disease-models/wwox/research/drug_repurposing/catalog/README.md` ("Licence reconciliation") | MIXED — share-alike (ChEMBL CC BY-SA 3.0, GtoPdb ODbL / CC BY-SA 4.0, ClinPGx CC BY-SA 4.0) and non-commercial (DTC, CKB-CORE, CGI and others, inside DGIdb rows) terms apply to parts of the tracked data; the MIT licence does not cover those parts |
| Public GEO series, iLINCS / LINCS L1000, ClinicalTrials.gov raw pages, NCBI RefSeq record NM_016373.4, PRISM and Drug Repurposing Hub tags, OmniPath-derived network edge tables | per source; see the section "Added components of the drug-repurposing and analysis work" below | MIXED — derived statistics and identifiers only, except the raw ClinicalTrials.gov pages, one RefSeq record and the share-alike edge tables, each described below |
| SciPy 1.18.1 | BSD-3-Clause | PUBLIC — release-analysis dependency, installed separately |
| NumPy 1.26.4 / 2.0.2 | BSD-3-Clause | PUBLIC — optional MD / release-analysis dependency, not redistributed |
| OpenMM 8.1.1 | MIT for most source; LGPL for CUDA/OpenCL platforms; additional bundled notices may apply | MIXED — optional dependency, not redistributed |
| PDBFixer 1.12 | MIT in the retained package metadata | PUBLIC — optional dependency, not redistributed |
| MDTraj 1.10.3 | LGPL-2.1-or-later; separately licensed subcomponents may apply | MIXED — optional dependency, not redistributed |

## Explore First 3.5 Experimental

**Optional external skill, excluded from distribution.** EF35-GA20-B18C-PLAN, 2026-12-29.
[Loop 4](LEGEND_LOOP_4.md#galeno-v20) supports a separately authorized local copy.
LEGEND supplies no licence to install, reproduce, adapt or redistribute this package.

The supplied `Explore-First-3.6-vs-3.5-test.zip` (SHA-256
`8bb9a41f7efe8d1e1771c9958d33c4684257ffb196ad128acdf0ecb367c2143d`)
identifies contestant B as Explore First 3.5 Experimental (Codex) in
`regole_e_punteggi/protocollo.md`. All seven files in `skill/explore-first-3.5/`
matched the inspected installation byte for byte. Two standalone ZIPs held
the same files under `explore-first/` (SHA-256
`669ac9736348eef90f72b7baca60bb17666675e98bff66ff12a7a9315a8bfb96`
and `b4bd3e6cac41677341d1932c33c55e3addaf782c5102a38340da63d556779acd`).

No rights holder, licence grant, third-party source ledger or definitive credit
requirements could be established for the entry, interface or five references.
The Codex label identifies the variant. It does not identify a licensor.
[OpenAI Europe terms, Content](https://openai.com/policies/eu-terms-of-use/)
and [Services Agreement §4.1](https://openai.com/policies/services-agreement/)
address rights between the contracting parties. The applicable agreement,
inputs and chain of title remain unverified. LEGEND's [MIT licence](LICENSE)
cannot supply missing third-party rights.

`Explore-First-3.8-fonti.md` covers another release. Its account of sources
does not clear 3.5. Exclude archives, upstream text and code, prompts, tests,
answers, datasets and reports. Before any import, document the rights holder's
grant for intended use, modification and redistribution for each item, trace
upstream contributions and satisfy their licences, credits, notices and change
marking requirements. Keep unresolved items out.

Compare SHA-256 from the authorized skill directory. A match establishes
file identity only.

```text
70cf0d17f87f6a703b14b23f20042d27124e96b54a579a3316f25bd3eba47d75  SKILL.md
ed28a976be0b8be1be7743076aba4e6960d8874aea40db095734839417177047  agents/openai.yaml
3d0d0a8148624601213f90cdc7e8d5aeaef1b01f42ffdf3e2374e11a52058c7d  references/blind-comparison.md
aec1831768c84704028d11b17e1ebda67e0c219412fa1747601d4b55603e34cc  references/clues-to-hypotheses.md
650d4dc0d8992cd4eb6170c38cc98faee511697ab1848fa1d4982b8549df460b  references/forecast-review.md
bd8463a9b329fafcff3e9c173cb823cd900a3b8ae86ebfa6527f9a3ae42a5edd  references/missing-node.md
1eb424bb41f8121aa86cc727aeabec412f1832217dd0547d71f980b13545a2ab  references/research-choice.md
```

## AlphaFold Protein Structure Database

Shipped AlphaFold-derived assets are identified in `DATA_SOURCES.md`.

- Copyright: DeepMind Technologies Limited.
- Licence: Creative Commons Attribution 4.0 International (CC BY 4.0).
- Terms and disclaimer:
  <https://alphafold.ebi.ac.uk/assets/License-Disclaimer.pdf>
- Required scientific attribution includes the AlphaFold DB and relevant
  AlphaFold methods/database publications.

## NCBI ClinVar

ClinVar is a freely accessible public archive built from submitter records.
NCBI asks redistributors to attribute ClinVar and the relevant submitters.
ClinVar information is not independently verified by NIH and is not intended
for direct diagnostic or medical decision-making without professional review.

- Data-use and attribution page:
  <https://www.ncbi.nlm.nih.gov/clinvar/docs/maintenance_use/>

## GTEx

Only aggregated open-access GTEx-derived values are authorised in this
repository. Protected-access sequence data and full donor metadata are not
included and must never be introduced.

- Open-access download and acknowledgement guidance:
  <https://gtexportal.org/home/downloads/adult-gtex/overview>

## Meta FAIR ESM-2

Repository-generated ESM-2 scores derive from the archived Meta FAIR ESM
software/model family.

- Source and licence: <https://github.com/facebookresearch/esm>
- The source repository states that its source code is MIT-licensed.
- Model outputs remain computational predictions and require scientific
  citation of the relevant ESM-2 publication.

## ThermoMPNN

ThermoMPNN-derived predictions are shipped. The canonical public project is
Kuhlman-Lab/ThermoMPNN and its code/model repository is MIT-licensed,
Copyright 2023 Kuhlman-Lab.

- Source and licence: <https://github.com/Kuhlman-Lab/ThermoMPNN>
- Primary citation: Dieckhaus et al., *PNAS* (2024),
  DOI <https://doi.org/10.1073/pnas.2314853121>
- The exact commit and checkpoint used by the original WWOX run were not
  retained. The shipped output is labelled as a non-reproducible legacy public
  derivative and must not be represented as clean-clone reproducible.

## Monarch Initiative / Monarch Knowledge Graph

This repository links to the Monarch stack for public disease-level ontology
interoperability. It does not redistribute a Monarch KG dump. Monarch's web
application and source code use BSD-3-Clause; records integrated into the
knowledge graph retain the licences and attribution requirements of their
named upstream sources.

- Terms and source-specific licensing: <https://monarchinitiative.org/kg/terms>
- Status: `MIXED`; only citation, links, and separately licensed public
  ontology identifiers are used here.

## DisMech

This repository describes interoperability with the public DisMech
mechanistic-disease knowledge base but does not vendor its source or data.
The DisMech repository declares `BSD-3-Clause` in `pyproject.toml`.

- Source: <https://github.com/monarch-initiative/dismech>
- Status: `PUBLIC`, citation/audit only.
- Caution: the upstream `LICENSE` copyright-holder field was still placeholder
  text when audited on 2026-07-25. Reconfirm with the maintainers before
  redistributing DisMech code or data; this does not block linking to it.

## Optional molecular-dynamics environment

The repository provides `environment-md.yml` as an opt-in reconstruction of a
previously working exploratory environment. It does not vendor these packages.

- NumPy 1.26.4 (optional MD environment) and 2.0.2
  (`requirements-analysis.txt`) — BSD-3-Clause:
  <https://github.com/numpy/numpy/tree/v1.26.4>
  and <https://github.com/numpy/numpy/tree/v2.0.2>
- SciPy 1.18.1 (`requirements-analysis.txt`) provides numerical optimization and statistics.
  The [SciPy license](https://github.com/scipy/scipy/blob/v1.18.1/LICENSE.txt) is BSD-3-Clause.
  Binary distributions include separate notices for bundled libraries.
- OpenMM 8.1.1 — most source is MIT; CUDA/OpenCL platforms are LGPL, with
  additional component notices:
  <https://github.com/openmm/openmm/releases/tag/8.1.1>
- PDBFixer 1.12 — MIT according to the retained 1.12 package metadata:
  <https://github.com/openmm/pdbfixer/blob/v1.12/LICENSE>
- MDTraj 1.10.3 — LGPL-2.1-or-later, with separately licensed subcomponents:
  <https://github.com/mdtraj/mdtraj/blob/1.10.3/LICENSE>
- PyMuPDF 1.28.2 (`requirements-analysis.txt` and the optional environment, pinned
  2026-09-11) — AGPL-3.0-or-later, from Artifex Software, with a commercial licence
  offered separately; MuPDF, the C library it binds, carries the same terms:
  <https://github.com/pymupdf/PyMuPDF/blob/1.28.2/COPYING>. Used only as a local
  extractor for text layers and page renders of lawfully held files; no PyMuPDF or MuPDF
  code is vendored or redistributed here. Extraction receipts written before the pin name
  1.26.5; `reacquire.py` names a digest that moves between the two `EXTRACTOR_DRIFT`.

Users who materialize the optional environment receive the packages under
their upstream terms and should retain the notices supplied by those packages.

## Public literature

PMIDs, DOIs, bibliographic facts, and repository-authored summaries do not
license the underlying article text. The dated PubMed seed contains only
bibliographic metadata and an export-time availability flag; no abstract is
included. No publisher PDF or copyrighted full text is authorised for
publication through this repository.

## Added components of the drug-repurposing and analysis work

Added 2026-10-29 (IT8 P2 licence corrections; evidence and open items in
`disease-models/wwox/research/drug_repurposing/licence_corrections_it8_20261029.md`). The MIT
`LICENSE` does not cover any of the third-party content listed here. Not legal advice.

- **Public GEO series** (GSE156243, GSE126075, GSE215425, and GSE92742 for LINCS L1000). Only
  statistics and per-gene or per-signature values computed in this repository from the public
  deposits are committed, never the deposited matrices. NCBI states that it itself places no
  restriction on the use of data it holds and that submitters may claim rights it cannot grant
  (<https://www.ncbi.nlm.nih.gov/home/about/policies/>, read 2026-10-29); the GEO-specific
  disclaimer page could not be read. Cite the deposit and its paper when reusing a derived table:
  Samarasinghe et al., *EMBO Mol Med* 2021 (GSE156243, PMID 34268881); the GSE126075 and GSE215425
  papers are named in the analysis folders.
- **iLINCS / LINCS.** Signature metadata and census counts only. The iLINCS terms as read on
  2026-10-23 are recorded in `disease-models/wwox/research/drug_repurposing/ACKNOWLEDGEMENTS.md`
  (CC BY; cite Pilarczyk et al., *Nat Commun* 2022, 13:4678); the iLINCS about page read on
  2026-10-29 points to a terms page that was not readable. The LINCS data-policy page was not
  readable (script-rendered).
- **ClinicalTrials.gov raw API pages** (`clinical_census_20261020_raw/`, 7 files). Registrant-submitted
  study records, kept as raw evidence of the census. The ClinicalTrials.gov terms page is
  script-rendered and was not readable. NLM asks that its data be acknowledged with the phrase
  "Courtesy of the U.S. National Library of Medicine"
  (<https://www.nlm.nih.gov/databases/download/terms_and_conditions.html>, read 2026-10-29), and says
  that non-government content may be protected by copyright and that reusers must satisfy it
  (<https://www.nlm.nih.gov/web_policies.html>, read 2026-10-29). Courtesy of the U.S. National
  Library of Medicine. Do not republish the free-text fields of these pages as a corpus.
- **NCBI RefSeq record NM_016373.4** (`ptc_readthrough_it4_e1a_20261028/input_NM_016373.4.gb`).
  NCBI states that information created by or for the US government on its site is within the public
  domain and asks for acknowledgement of NLM (NCBI policies page, read 2026-10-29). Source: NCBI
  RefSeq, National Library of Medicine; the record was not altered.
- **PRISM and Drug Repurposing Hub.** In `join/cards.json` only source tags on a few compound-level
  lines. In the raw DGIdb responses (`gse156243/kg_lookup/` and
  `lucas_clarke_followup_20261026/dgidb_raw/`), however, both appear as claim sources with their rows
  (PRISM in 14 of those files, the Hub in 14), together with MOAlmanac rows (3 files) and dGene entries in
  the Monarch association files (4 files); the catalogue holds no row of them. DGIdb reports the Drug
  Repurposing Hub as CC BY 4.0 and PRISM as supplementary data of a copyrighted journal article
  (DGIdb service, read 2026-10-29); the Hub site itself could not be read (certificate error).
- **ChEMBL raw responses** (`lucas_clarke_followup_20261026/chembl_raw/`, 46 files, and the ChEMBL
  parts of the raw DGIdb/Monarch folders). Unmodified ChEMBL web-service output, CC BY-SA 3.0
  Unported (<https://chembl.gitbook.io/chembl-interface-documentation/about>, read 2026-10-29). Credit
  line required by ChEMBL: "ChEMBL data is from https://www.ebi.ac.uk/chembl/ - the version of ChEMBL
  is" the release named in each file or `catalog/cache_manifest.json`
  (<https://chembl.github.io/chembl-licensing/>, read 2026-10-29). Licence text:
  <https://creativecommons.org/licenses/by-sa/3.0/legalcode>; a copy is in
  `disease-models/wwox/research/drug_repurposing/view/shareable_package/LICENSES/CC-BY-SA-3.0.txt`.
  Anyone redistributing these files, or an adaptation, must keep that licence on them.
- **ChEMBL-derived tables of IT10** (`disease-models/wwox/research/drug_repurposing/hif_it10_p21_20261031/chembl_potency_rows_it10_p21.tsv`
  (955 rows), `chembl_mechanism_it10_p21.tsv` (11) and `recovery_it10_p23_20261031/tnk2_chembl_activities_selected.tsv` (29)). Rows and
  per-compound-target aggregates adapted from the ChEMBL web service, CC BY-SA 3.0 Unported
  (<https://chembl.gitbook.io/chembl-interface-documentation/about>, read 2026-10-30); they stay under that licence, not under the MIT licence of the
  repository. Credit line required by ChEMBL: "ChEMBL data is from https://www.ebi.ac.uk/chembl/ - the version of ChEMBL is" ... **the release of these
  responses was NOT recorded**: the service log (`service_log_identity_it10_p21.tsv`) holds URL, date (2026-10-30), HTTP code and a hash, no release field.
  Three things are kept apart: (1) the live queries of 2026-10-30; (2) the service status read on 2026-10-31 11:50Z, which reported ChEMBL_37 (2026-05-01),
  a context observation and not an attribution; (3) the catalogue cache of `catalog/cache_manifest.json`, ChEMBL_37 (2026-05-01) retrieved
  2026-10-27, a different artefact. The release of the 2026-10-30 responses is therefore expected but not demonstrated to be ChEMBL_37; the credit line
  names no release for them.
- **Cell Painting Gallery / JUMP** (`complementary_it10_p24_20261031/results/jump_*.tsv`): values computed from data released under CC0 1.0 (AWS Open Data
  registry entry, read 2026-10-30); the registry asks to cite Chandrasekaran et al., Nat Methods 2024 (CPJUMP1). No JUMP profile is redistributed.
- **openFDA label sentences** (`hif_it10_p21_20261031/labels_us_*.tsv`): openFDA content, CC0 1.0 per <https://open.fda.gov/terms/> (read 2026-10-31), with the
  site's reservation that some data may not be public domain.
- **Raw DGIdb and Monarch KG responses** (`gse156243/kg_lookup/`, `lucas_clarke_followup_20261026/dgidb_raw/`).
  DGIdb is a container: its service reports a licence per source and none for itself (read 2026-10-29).
  The responses therefore carry rows under non-commercial or unclear terms (DTC CC BY-NC-SA 3.0, CKB-CORE
  CC BY-NC-SA 4.0, CGI CC BY-NC 4.0, TTD, OncoKB, COSMIC, MyCancerGenome and others, all as reported by
  DGIdb). They are research evidence only; they are not covered by the MIT licence and must not be
  reused commercially or redistributed. Their disposition is a reserved decision of the operator.
- **DGIdb claim-source table** (as reported by the DGIdb service on 2026-10-29): ChEMBL CC BY-SA 3.0;
  GuideToPharmacology CC BY-SA 4.0 (its own site: database ODbL, contents CC BY-SA 4.0); ClinPGx
  CC BY-SA 4.0; DTC CC BY-NC-SA 3.0; CKB-CORE CC BY-NC-SA 4.0 (also read on ckb.jax.org/about/index, 2026-10-29); CGI CC BY-NC 4.0; CIViC CC0 1.0;
  DoCM CC BY 4.0; FDA and NCI "public domain" (NCI: see `DATA_SOURCES.md`); COSMIC free for
  non-commercial use only (its own licence page, read 2026-10-29: commercial R&D, products and
  clinical reporting need a commercial licence); OncoKB restrictive, non-commercial; MyCancerGenome
  restrictive, custom, non-commercial; TTD "unclear"; TdgClinicalTrial, TEND, TALC, HingoraniCasas and
  similar tables are supplementary tables of copyrighted publications. DGIdb also lists four other
  share-alike sources: HumanProteinAtlas (CC BY-SA 3.0), IDG and Pharos (CC BY-SA 4.0) and MOAlmanac
  (ODbL; contents GPLv2; its own terms page, read 2026-10-29, adds that works produced using the data must be
  licensed under the ODbL and that diagnostic and clinical use is prohibited). The catalogue holds no row
  of HumanProteinAtlas, IDG or Pharos (checked 2026-10-29); the raw DGIdb responses hold MOAlmanac rows in 3
  files and none of the other three.
- **OmniPath-derived network edge tables** (`network_comparison_it7_p3_20261029/inputs/`). Rows come
  from the OmniPath web service (<https://omnipathdb.org>) and carry, per row, the source resources and,
  in `resource_licences.tsv`, the licence label OmniPath gives each resource. Resource labels found there
  include CC BY 4.0, CC0 1.0, MIT, BSD, CC BY 2.5, **CC BY-SA 4.0 (TRRUST, KEGG-MEDICUS, PhosphoPoint)**,
  **CC BY-SA 3.0 (SignaLink3, Guide2Pharma, TFe, ARN)**, GPLv3 (CellChatDB, CellTalkDB, ICELLNET, LRdb),
  LGPLv3 (HTRIdb, RegNetwork, PAZAR, ORegAnno), CC BY-ND 3.0 (DIP), DSL (InnateDB), NAR Open Access (TRED,
  dbPTM), Informal, Artistic-2.0. TRRUST was confirmed at its own site on 2026-10-29: "freely available for
  both academic and commercial use under the Creative Commons Attribution-ShareAlike 4.0 International
  (CC BY-SA 4.0) license ... appropriate attribution ... adapted material is distributed under the same
  license" (<https://www.grnpedia.org/trrust/>). The other labels are OmniPath's, not read at the
  resources. No single licence describes either table: each row follows the resources it lists. Rows
  that list only CC BY / CC0 / MIT / BSD resources: 55,465 of 55,760 (SIGNOR table) and 36,959 of 51,621
  (CollecTRI table). Rows that list a share-alike resource but nothing incompatible: 156 and 7,117. Rows
  that list a resource with a GPL, LGPL, ND, DSL, NAR or informal label: 139 and 7,545; whether those rows
  can stay under any common label is open and is recorded in the corrections file. Attribution:
  "SIGNOR (CC BY 4.0) and the resources in resource_licences.tsv, via OmniPath (Turei et al.)".
- **Adapter cache of the join step** (`disease-models/wwox/research/drug_repurposing/join/adapter_cache/`, 68
  small query responses, 680 KB: 12 ChEMBL, 12 openFDA, 1 Open Targets, 43 PubTator3; each file carries its own
  `licence`, `citation` and `retrieved_at` fields), and `lucas_clarke_followup_20261026/opentargets_*`.
  Open Targets: terms read at <https://platform-docs.opentargets.org/licence> on 2026-10-30, "Open Targets
  Platform is marked with CC0 1.0", with a request to cite the latest publication; no obligation, the
  citation is a courtesy (Open Targets Platform, <https://platform.opentargets.org>, public GraphQL service).
  openFDA: CC0 (see the entry above). ChEMBL: the 12 files are small extracts (identifiers and preferred
  names of nearest molecules) of ChEMBL under CC BY-SA 3.0; they stay under that licence, not under MIT, and the
  credit is the one given for the raw ChEMBL responses above. PubTator3: the file field says "NCBI public
  domain"; the PubTator3 page itself returned only its title on 2026-10-30 (script-rendered), so that
  statement is UNVERIFIED at source; NCBI's general policy (read 2026-10-29) places no restriction on data it
  holds and asks for acknowledgement of the NLM.

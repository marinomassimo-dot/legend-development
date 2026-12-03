# FULLTEXT_READ_RECEIPTs prepared (NOT appended to the ledger; the orchestrator of the ledger decides)

No receipt is offered for the primary paper PMID 33914858: its body was not reached; its depth stays as held (supplement bundle and quoted sentences, no Methods body).

Three open papers were read at selected-passage depth only (the paragraphs named), so each is `queried_not_full_read`, not a complete read.

```yaml
FULLTEXT_READ_RECEIPT:
  event_id: FTR-20261203-PMID34634460-ADV397
  record_kind: contemporaneous_receipt
  study_id: {pmid: "34634460", doi: "10.1016/j.nbd.2021.105529", pmcid: "PMC8609180"}
  workflow: ad-hoc route, NCBI efetch db=pmc XML, ADV-397
  evidence_depth: queried_not_full_read
  source_locator: PMC8609180 (efetch XML saved in routes/r8_efetch_PMC8609180.xml)
  coverage: {methods: "Animals paragraph read", results: "first results paragraph read", other: not_read}
  verbatim_locators: see delegate_input/PASSAGES_OPEN_SOURCES.md, ids P1.43 and P1.10
  prior_receipt: null
  reread_reason: first_read
FULLTEXT_READ_RECEIPT:
  event_id: FTR-20261203-PMID23254685-ADV397
  record_kind: contemporaneous_receipt
  study_id: {pmid: "23254685", doi: "10.1002/jcp.24308", pmcid: "PMC3943428"}
  workflow: ad-hoc route, NCBI efetch db=pmc XML, ADV-397
  evidence_depth: queried_not_full_read
  source_locator: PMC3943428 (routes/r8_efetch_PMC3943428.xml)
  coverage: {methods: "ES cell and chimera paragraph read", results: "allele generation paragraphs read", other: not_read}
  verbatim_locators: P2.8, P2.13, P2.14
  prior_receipt: null
  reread_reason: first_read
FULLTEXT_READ_RECEIPT:
  event_id: FTR-20261203-PMID34831305-ADV397
  record_kind: contemporaneous_receipt
  study_id: {pmid: "34831305", doi: "10.3390/cells10113082", pmcid: "PMC8623516"}
  workflow: ad-hoc route, NCBI efetch db=pmc XML, ADV-397 (review; restatement of the line only)
  evidence_depth: queried_not_full_read
  source_locator: PMC8623516 (routes/r7_efetch_PMC8623516.xml)
  coverage: {introduction: not_read, main: "one paragraph read (section 2.2) and one reference-list entry", other: not_read}
  verbatim_locators: P3.24 and R1
  prior_receipt: null
  reread_reason: first_read
```

Restatement-only passages (the two Introduction paragraphs of PMC8649866 and PMC13343157, ids P4.9 and P5.7) were read for one sentence each and carry no receipt.

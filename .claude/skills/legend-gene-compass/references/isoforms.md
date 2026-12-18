# Which transcripts can encode the relevant product?

Apply this check before interpreting an untreated change, a drug response or preservation of a proposed compensation. Run it separately for each model, stage, cell population, allele and functional product. Keep the signs and the missing measurements visible. A sequence match is a hypothesis about coding potential. Translation, abundance, location and activity still need independent evidence.

## Choose the product before opening drug responses

1. Specify the compartment and required molecular function. Freeze the species, release, versioned gene ID, transcript universe, reference accession and sequence hash, required segments with source, detection floor and unit definition. A canonical receptor, a soluble decoy and a neuron-specific accessory chain can share a symbol. Use separate manifests for competing products. Explain any choice prompted by the data.
2. Use the complete set of quantified transcripts for the gene, including short, decay and retained-intron models. Check that the quantifier used this exact annotation. Record the quantifier, sample provenance, assignment uncertainty and any exclusions. Never distribute a gene count across inferred products by assumption. A 3′ tag shared between isoforms, a gene-level screen or a model prediction leaves the product unresolved. Obtain distinguishing junctions or full-length measurements when needed.
3. For an altered coding allele check the actual phased RNA sequence, relevant splicing, decay and allele-specific abundance. A reference transcriptome cannot certify a functional product from a mutant allele. Use a matching haplotype annotation only where supported. Treat alternate initiation, readthrough, RNA editing and nonstandard translation separately.

## Input and commands

Use one local JSON manifest per contrast. Paths resolve from its directory. This example specifies a mouse SIGIRR sensitivity check on [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) with [Q9JLZ8](https://www.uniprot.org/uniprotkb/Q9JLZ8/entry). The intervals, read length and threshold are illustrative choices for a retrospective check. They establish neither necessity nor sufficiency.

```json
{
  "source": "GSE158682 neuronal deletion cortex, one row per library",
  "release": "Ensembl 92 GRCm38",
  "context": "ctx",
  "species": "mouse",
  "model": "wwox",
  "mode": "baseline",
  "floor_tpm": 0.1,
  "read_length": 75,
  "cdna": "Mus_musculus.GRCm38.cdna.all.fa.gz",
  "tpm": "GSE158682_Wwox_neuronal_Del_Cortex_RNA_TPM_Table.txt.gz",
  "design": "design.tsv",
  "genes": {
    "SIGIRR": {
      "gene_id": "ENSMUSG00000025494.8",
      "protein": "Q9JLZ8.fasta",
      "accession": "Q9JLZ8",
      "segments": [[9,108],[118,138],[162,306]],
      "rationale": "Check retention of Ig-like, transmembrane and TIR sequence in one product"
    }
  }
}
```

- **Design**. Tab-separated `sample unit arm` as in [stability](stability.md). One observation per unit and arm. Reuse an ID across arms only for a paired unit. Collapse technical repeats first. In the example assign the four `CRTX_S_Ctrl_*` libraries to `reference_vehicle` and the three `CRTX_S_KO_*` libraries to `mutant_vehicle`. Here vehicle labels denote untreated groups. Keep library omissions descriptive unless biological independence is established.
- **Abundance**. Supply linear TPM in a TSV with `transcript` followed by exactly the sample columns, or Salmon-style `Name Length EffectiveLength` followed by those columns. Plain text or gzip. Reference and treated libraries must have consistent normalization. Keep zeros measured by the assay. A missing transcript row, release mismatch or missing sample requires reconciliation. The script checks selected models against the supplied FASTA. It cannot detect a model omitted from both files.
- **Sequences**. Use sense spliced nuclear cDNA FASTA with Ensembl-style headers such as `>TX.1 gene:G.1 gene_symbol:X transcript_biotype:protein_coding`. Use a single full-length protein FASTA per product with its accession as the first token or a UniProt header. Keep sequence versions and hashes in the analysis record. Optionally add `cds_starts` mapping transcript IDs to curated 1-based start positions with `cds_source`. Otherwise the script searches all three sense frames and marks predicted starts. Segments are optional ordered, non-overlapping 1-based inclusive amino acid ranges. Require meaningful functional regions. Omit them for exact-only analysis.
- **Assignment**. Use optional `resolved` lists of transcript IDs only with a documented `assignment_source` for this assay. Estimates from short-read allocation alone are insufficient. With `read_length`, count positions whose unambiguous sequence is absent from every model of this gene outside the tested group. Zero raises an alert for an expressed group member. This within-gene test says nothing about observed coverage, other loci, paired fragments, sequencing errors or actual support for a junction. Repeat with plausible lengths.

From the repository root, with inputs supplied locally, run

    python3 -B .claude/skills/legend-gene-compass/scripts/isoforms.py assay.json
    python3 -B .claude/skills/legend-gene-compass/scripts/isoforms.py assay.json --view transcripts
    python3 -B .claude/skills/legend-gene-compass/scripts/isoforms.py assay.json --view units
    python3 -B .claude/skills/legend-gene-compass/scripts/direction.py --context ctx --genes SIGIRR --isoforms assay.json

Use `--isoforms` on each applicable entry point. The assay must match the reported context and contrast.

| Mode | Arms | Where to attach |
|---|---|---|
| `baseline` | reference_vehicle, mutant_vehicle | `preflight.py` with selection data, or `direction.py` without exposure for a WWOX anchor |
| `four` | reference_vehicle, reference_drug, mutant_vehicle, mutant_drug | `gene_compass.py`, `direction.py` with means or matrix, or `stability.py` |
| `reference` | reference_vehicle, reference_drug | `direction.py` with shifts or shift matrix, or `stability.py`. No disease gap or gain |

Use model `wwox` or `transfer` for baseline and four arms, `reference` for reference-only shifts. A transfer retains the WWOX context being compared and names the actual source species. Verify orthology and equivalence of the product separately. Built-in aggregate examples lack a matched transcript assay. Repeat each alternative design separately. For gene means, compare on mean log2(1 + summed TPM) within each arm. The join checks agreement within 0.00001 on this scale, on shift alone for reference projections and per sample for the primary stability design. A sign-only WWOX anchor can only be checked for direction. Confirm provenance, compound and exposure independently. If scales differ, run the transcript audit separately. Never force a join.

## Read the result

- `total` includes every supplied model for the gene. `exact` requires a protein-coding model encoding the complete reference followed by a stop. `compatible` is a sensitivity analysis including exact matches and coding models retaining all specified segments in order in one complete start-to-stop frame. The two subsets overlap. Never add their abundances. Other coding models remain unresolved. Decay, retained-intron and other biotypes remain visible in the transcript view. Exclusion from this test does not establish biological inactivity.
- Sum linear TPM within each library before transformation. The standalone summary shows arithmetic TPM means, counts reaching the floor and log-scale contrasts. A sparse arm has at most half its units reaching the floor. A missing model yields NA. An all-zero group retains its observed zeros with no directional estimate. Signs use a numerical zero tolerance of 1e-10. This is no biological effect threshold. Inspect magnitudes, residuals and uncertainty even when signs agree.
- `isoform_status` is `unassessed` without a profile, `unresolved` without a measurable compatible subset, `discordant` for conflicting directions or crossings, `limited` for other warnings and `sequence_concordant` only for agreement without warnings. Inspect `isoform_flags` together with the original gene assessment. Look for opposing transcript directions, discrepancies between linear and log contrasts, loss of a sign after deleting a unit across arms, sparse detection, uncertain assignment and disagreement with a fixed anchor. Aggregated marker axes remain gene-set evidence.
- **Decision**. Withhold a product-specific reversal or preservation claim on missing, unstable or discordant evidence. A move toward reference driven by decay-prone transcripts warrants a different experiment from a shift in the membrane form. Even a concordant profile supports RNA prioritization only. Keep the matched-gene result at gene level. Repeat specificity controls for the same product definition before claiming specificity. Require a protein or functional readout, preserved evoked activity and appropriate exposure before changing a compound decision.

# Reproduction guide

Analysis by LEGEND SCI_CODEX. All observations are from public processed files. Article checks were targeted to the linked results, figure legends, tables, supplements or abstracts. No claim of complete article coverage. No independent observation is created by reanalyzing another readout of the same tissue.

## Inputs

Use the original filenames in the checksum lists [WWOX](inputs.tsv), [isoforms](protein_inputs.tsv), [normal references](external.tsv), [injury](rival_inputs.tsv), [benchmark](benchmark_inputs.tsv), [mitochondrial peers](mito_inputs.tsv) and [proteins](proteome_inputs.tsv). Fetch processed series files by accession through [GEO](https://www.ncbi.nlm.nih.gov/geo/). Do not use the clinical examples from any private source. The root variables below refer to local paths, and no raw counts are redistributed.

- F contains geo/GSE158681, geo/GSE158682, geo/GSE158684 (decompressed archive members, still individually gzipped), geo/GSE156243, geo/GSE52564_raw, geo/GSE73721 and geo/HPA_single_nuclei (the [HPA single nuclei](https://www.proteinatlas.org/about/download) archive in external.tsv). The older mouse matrix goes in deepening_downloads/gse215425. F/coordination/GC_220_ISOFORMS_20261217/source contains the [GRCm38 release 92 annotation](https://ftp.ensembl.org/pub/release-92/gtf/mus_musculus/Mus_musculus.GRCm38.92.gtf.gz) named r92.gtf.gz and the mouse reference proteins named mouse_reference.gz. Match the archived sequence hashes. PEP points to [release 92 peptides](https://ftp.ensembl.org/pub/release-92/fasta/mus_musculus/pep/Mus_musculus.GRCm38.pep.all.fa.gz).
- E holds the files from GSE192490, GSE161398, GSE237321, GSE138100, GSE153976, GSE302277 including its series matrix and GSE79380. Use the LEFT file for GSE153976. J holds the processed TPM from GSE272573. E also holds the two species spreadsheets from [MitoCarta 3.0](https://www.broadinstitute.org/mitocarta/mitocarta30-inventory-mammalian-mitochondrial-proteins-and-pathways), the [regional proteome workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC9132937.1/41467_2022_30623_MOESM4_ESM.xlsx), [DataSheet3.XLS](https://pmc-oa-opendata.s3.amazonaws.com/PMC5303712.1/DataSheet3.XLS) and [the C8 supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC8414667.1/13041_2021_842_MOESM1_ESM.docx) renamed oct8.docx. For the latter two match the checksums below.
- E also holds three byte ranges of [PXD010781 txt.zip](https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/09/PXD010781/txt.zip). Read inclusive offsets 2961166717–2971061000 as PXD010781.group, 2971061774–2971127309 as PXD010781.footer and 1830610203–1830611002 as PXD010781.design. The extraction checks the member CRC against the central directory. Changes to the archive may require new offsets. The primary mitochondrial analysis uses the deposited MaxQuant protein groups and experimental design, without raw-spectrum reprocessing.

## Units and analytical decisions

- Start from the adjacent [entry module](../gsh_entry/entry.py). Mixed regional transcript estimates, organoid gene counts and nuclear UMIs have different denominators. All ratios face loss over control. No single nucleus or UMI is treated as an animal. Library-level omissions and sign stability are descriptive. Neither GSE158681/2 nor nuclei from GSE158684 replicate the other as independent studies. The human whole organoids address portability, with cell composition, species, stage and genotype left unresolved. P47T SCAR12 is a different disease model.
- The initial common-stratum calculation and the alternate overlap weights address observed differences only. [Stage genes](markers.tsv) come from independent developmental data with the tested genes and identity markers withheld. [Redrawing](depth.py) UMIs reruns cell selection. The [matched peers](background.py) check how many other genes change at similar abundance. Reused nuclei and technical draws cannot give biological confidence intervals. Unequal capture, marker loss, endogenous RNA content, injury and genuine changes in cell state remain possible. Marker-based calls are enrichments.
- [Isoform checks](products.py) follow historical transcript IDs. Exact translation compatibility is narrower than complete coding annotation. Neither estimate measures protein. Uniform path ambiguity in [sharing.py](sharing.py) is a hypothetical transfer to alternative isoforms with a compatible exon path. It omits alignment errors and sequence variation. [Mitochondrial peers](mitopeers.py) use 25 or 50 neighbors or a strict caliper within 0.5 log2 control abundance and 0.25 log2 initial effect when matching both. Use held-out contrasts for direction. A sparse local neighborhood weakens specificity claims.
- The benchmark uses **submitted adjusted results** in GSE302277, with 5 control and 4 knockout libraries, and counts the 596 calls below 0.05. It does not re-fit the authors’ differential expression model. Of 575 unique coding calls, 554 overlap the tested positive universe. Exclude the perturbation genes before scoring. The centered effect compares signed differences against abundance neighbors. All 10 ways to choose 2 controls among 5 juvenile hippocampal libraries assess sensitivity to labels. No post-selection test of enrichment or correction across the many exploratory screens is claimed.
- [Healthy mitochondrial data](https://pubmed.ncbi.nlm.nih.gov/31501572/) include six paired preparations per region. Do not combine regions as independent animals. Group-level tandem identifications do not certify every peptide in every preparation. Match-between-runs quantification and changes after normalization constrain interpretation. The independent [regional tag study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9132937/) used endogenous biotinylation-sensitive methods, imputed values and few animals per tag. A tagged signal is not a flux. The [published reconstruction](https://pmc.ncbi.nlm.nih.gov/articles/PMC5303712/) checks reaction plausibility only. Transport or a reaction without a specific gene assignment cannot validate entry.
- All [capacity simulations](capacity.md) are conditional. Initial axes and subsequent challenges are in [model.md](model.md). A feasibility count changes with the chosen design space. The optimization has no genotype-dependent inputs. It cannot predict how many affected animals would benefit. Oxygen use, ATP reserve and redox cost are bounds, not measured fluxes. The GABA and glutathione calculations specify withdrawal loads rather than predicting transmitter tone or ROS.
- Targeted primary reads, RNA estimates, external context, model output and proposed discriminators are separate evidence classes. None demonstrates that the WWOX astrocyte receives an effective concentration of the named compound or that the circuit improves.

## Replay

Run inside this folder in a clean copy. Command order matters. Set absolute F, E, J, PEP and an empty disposable cache directory K outside this folder. Original environment used NumPy 2.5.3 with xlrd 2.0.2 for legacy inputs, NumPy 2.5.5 with openpyxl 3.1.5 for modern spreadsheets, and NumPy 2.5.5 with SciPy 1.18.1 for numerical optimization. Equivalent environments can run each command with the same Python executable. Maintain the adjacent directory layout. Small last-decimal differences or alternate optima can occur. Do not reuse the intermediate array cache across revisions.

```bash
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
: "${F:?}" "${E:?}" "${J:?}" "${PEP:?}" "${K:?}"
mkdir -p "$K"
python3 -B analysis.py "$F"
python3 -B reference.py "$F" "$E"
python3 -B stage.py "$F"
python3 -B balance.py "$F"
python3 -B products.py "$F" "$PEP"
python3 -B sharing.py "$F"
python3 -B rivals.py "$F" "$E" "$J"
python3 -B proteome.py "$E"
python3 -B benchmark.py "$F" "$E"
python3 -B contrasts.py "$F" "$E"
python3 -B mitopeers.py "$F" "$E"
python3 -B repair.py "$F" "$E" "$J"
python3 -B vascular.py "$F"
python3 -B feedback.py "$F"
python3 -B topology.py "$E"
python3 -B crosscheck.py "$E"
python3 -B depth.py "$F"
python3 -B background.py "$F"
```

The following block needs no biological matrices. Allow several CPU hours for all sweeps. For a fast check run only test_carbon.py against the supplied tables.

```bash
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
: "${K:?}"
python3 -B network.py
python3 -B stress.py "$K/sim"
python3 -B repeat.py "$K/rep"
python3 -B delivery.py "$K/delivery"
python3 -B threshold.py "$K/caps"
python3 -B distinguish.py "$K/diagnostics" "$K/rep" "$K/delivery"
python3 -B capture.py "$K/capture"
python3 -B timing.py "$K/timing" "$K/delivery" "$K/rep"
python3 -B continuum.py "$K/smooth"
python3 -B access.py "$K/access" "$K/smooth"
python3 -B energy.py "$K/energy" "$K/delivery"
python3 -B reentry.py "$K/reentry" "$K/delivery"
python3 -B relief.py "$K/relief" "$K/caps"
python3 -B test_carbon.py
```

Additional SHA-256 values

```text
63259f030f957b7bfb27fafd976621b3de004b436bba03d1fc33a2f0f7d30108  DataSheet3.XLS
4e3b148e442364397f97e14127ca6d58f4ddbd987cd955f57b0d867f803ba723  oct8.docx
```

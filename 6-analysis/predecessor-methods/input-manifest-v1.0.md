# Input Manifest v1.0: Materialized Anchor Inputs

**Bridge:** PDP-02-03-BRIDGE-001
**Freeze:** execution-freeze-v1.0.md (frozen 2026-10-03)
**Materialized:** 2026-12-12
**Reproduction order steps:** 1 (materialize metadata and sequence/protein manifests) and 2 (freeze checksums and QC table)

## What this is

The frozen anchor assemblies and proteomes, downloaded from NCBI at the exact
accessions and versions named in the execution freeze, with checksums and
quality metrics recorded before any clustering or endpoint computation.
Nothing in this manifest was selected or excluded because of how it affects
any result: the taxon set was closed by the freeze before results existed.

## Files

- `input-manifest-v1.0.tsv` (this directory, machine-readable): one row per
  accession with organism, assembly name and level, file names, byte sizes,
  SHA-256 checksums, genome span, record count, scaffold N50, ambiguous-base
  fraction, NCBI contig N50, protein count, and source FTP directory.

## QC summary

| Accession | Organism | Assembly level | Genome span (Gb) | Scaffold N50 (bp) | Ambiguous fraction | Protein count | Genome SHA-256 (short) |
|---|---|---|---:|---:|---:|---:|---|
| GCF_011100685.1 | Canis lupus familiaris | Chromosome | 2.482 | 64299765 | 0.000024 | 63650 | 55d9bdd260cc |
| GCF_048418805.1 | Vulpes vulpes | Chromosome | 2.396 | 139969695 | 0.000008 | 72554 | 2efa1c55646a |
| GCA_032313775.1 | Urocyon cinereoargenteus | Chromosome | 2.659 | 72908786 | 0.000001 | n/a | 178b65e07b52 |
| GCA_040955705.1 | Lycaon pictus | Chromosome | 2.384 | 64477381 | 0.000004 | 38824 | 66cb4da23bce |
| GCF_905146905.1 | Nyctereutes procyonoides | Scaffold | 2.387 | 53959811 | 0.000209 | 46625 | 1c382a7422a5 |
| GCA_024262425.1 | Chrysocyon brachyurus | Contig | 2.457 | 26543 | 0.000000 | n/a | ef5d0b8b4912 |
| GCA_024262445.1 | Speothos venaticus | Contig | 0.062 | 1710 | 0.000000 | n/a | 6e84bae8ee2a |
| GCA_023170115.1 | Speothos venaticus | Scaffold | 2.318 | 111912 | 0.009788 | n/a | 77b2f3d3a57f |
| GCA_018835635.1 | Vulpes lagopus | Scaffold | 2.359 | 132426530 | 0.039877 | n/a | 537eb2208451 |
| GCA_001883655.1 | Lycaon pictus | Chromosome | 2.357 | 64190785 | 0.101998 | n/a | 33df1a66edad |
| GCA_001887905.1 | Lycaon pictus | Chromosome | 2.358 | 63240551 | 0.072811 | n/a | 5eed93ba1abb |

## Gates applied (from the freeze)

- WGKS-A primary set: chromosome-level anchors passing the assembly gate
  (Canis, Vulpes vulpes, Urocyon, Lycaon maternal haplotype).
- GCM primary set: taxa with a versioned public proteome passing the
  completeness gate (Canis, Vulpes vulpes, Lycaon, Nyctereutes).
- Secondary/sensitivity anchors are materialized alongside and enter only
  the sensitivity sets named in the freeze.

## Epistemic tags

- OBS: deposited sequences and annotations, checksums, computed file metrics.
- INF: none at this step. No clustering, orthology, or endpoint has been
  computed yet.
- AUX: none invoked yet.
- PDP: none assigned yet.

## Next steps (freeze order)

3. Reconstruct the original GCM calculation on a small validation subset.
4. Reconstruct the original WGKS calculation on a small validation subset.
5. Run the same-taxon intersection (expected: Canis, Vulpes vulpes, Lycaon).
6. Lock those results before any maximal-set or sensitivity run.

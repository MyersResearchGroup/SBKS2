---
pmid: "39317847"
doi: "10.1038/s41589-024-01730-1"
title: "Partitioning of a 2-bit hash function across 66 communicating cells"
authors:
  - "Jai P. Padmakumar"
  - "Jessica J. Sun"
  - "William Cho"
  - "Yangruirui Zhou"
  - "Christopher Krenz"
  - "Woo Zhong Han"
  - "Douglas Densmore"
  - "Eduardo D. Sontag"
  - "Christopher A. Voigt"
journal: "Nature Chemical Biology"
journal_pages: "268–279"
journal_volume: "21"
journal_year: "2025"
published_online: "2024-09-24"
zenodo_doi: "10.5281/zenodo.13247698"
raw_dir: "raw/pmid-39317847"
flags:
  - "addgene-ids-not-stated-in-data-availability"
  - "part-and-plasmid-pages-not-yet-ingested"
---

# Partitioning of a 2-bit hash function across 66 communicating cells

## Summary

Padmakumar et al. partition a large genetic logic circuit across many communicating *E. coli* cells. They implement a **2-bit MD5-style hash** iteration as NOR/NOT logic, partition it under gate-per-cell and communication-channel constraints, design subcircuit DNA with **Cello 2.1**, and verify subcircuits genomically (including sender→receiver communication).

Key headline numbers from the paper abstract/results:

- **110** logic gates after optimization (from an initial Yosys NOR/NOT netlist of **131** gates)
- Partitioned into **66** *E. coli* strains / subcircuit assignments (with **41** distinct subcircuit designs constructed because some partitions were identical)
- About **1.1 Mb** total recombinant DNA introduced into genomes
- Genetic parts include a library of **12** orthogonal phage repressor–promoter gates (JR1–JR12 / P_JR1–P_JR12), sensors, and cell–cell communication devices (Lux/Cin/Rpa/Phl-family signals)

Provenance: abstract and Results in `raw/pmid-39317847/text/paper.md`; supplemental TOC and strain/part tables listed in `text/supplemental.md`.

## Biological / engineering context (for Resources curation)

### Chassis and landing pads

- Circuit/sensor strains are based on **_E. coli_ MG1655** derivatives.
- Important parental / reference strains named in Methods include **YJP_MKC174** (landing pads + sensor plasmid context) and **JAI_MKC300** (Δ*araC* Marionette sensor-array background used for subcircuit integration).
- Large payloads use genomic **attB2 / attB7 / attB5** landing pads.
- Cloning hosts include **NEB10β** and R6K/*pir* strains for certain origins.

Provenance: Methods “Strains, DNA constructs, media and chemicals” (`text/paper.md`).

### Media and inducers (candidates for `media` / `chemicals` tabs)

- Assays generally in **minimal M9** medium (composition listed in Methods).
- Routine cloning in **LB** / LB-agar.
- Inducers used in characterizations include IPTG, aTc, Cuma, Van, Ara, OC6, OHC14, DAPG, pC-HSL (and related supplements such as *p*-coumarate where noted).
- Antibiotics used in Methods: Kan, Carb, Tet, Spec, Gm, Cm (concentrations listed in paper Methods).

Provenance: Methods (`text/paper.md`). Full recipes prefer supplemental Methods if they conflict with main text.

### Genetic parts (Resources-relevant)

Expected library content for later part-page ingest (names from paper/supplemental; **sequences from GenBank/inventory only**):

- **Promoters / repressors:** phage repressor–promoter pairs JR1–JR12 (sources in Supplementary Table 1; non-final set in Table 2).
- **RBS:** including computationally designed weak RBS and BioBrick RBSs named in Methods (e.g. BBa_B0034, BBa_B0064).
- **CDS:** repressors, fluorescent reporters (*yfp* / *rfp* / *bfp*), communication-signal biosynthesis genes, sensors.
- **Terminators / insulators:** e.g. DT65 and other terminators/insulators named in figures and Methods.
- **Other / communication:** sender–receiver devices for OC6, OHC14, pC-HSL, DAPG pathways; operator sites; FRT/integration-related features appear in GenBank annotations.

Supplemental Table 11 is cited as the DNA-sequence table for parts; Zenodo GenBank files hold full subcircuit constructs.

### Design / software

- Verilog → **Yosys** logic synthesis to NOR/NOT.
- Custom **partitioning** + edge-coloring algorithms (Supplementary Figs. 2–3).
- **Cello 2.1** designs DNA from partitioned Verilog + UCF constraints built from the phage gate library and communication response functions.
- Code: Cello 2.1 (cellocad.org / CIDARLAB GitHub); MD5 simulation script (VoigtLab/MD5_Circuit). See Code availability.

## Data and sequence availability

From paper **Data availability** / **Code availability** (`text/paper.md`):

- Sequences for strains/plasmids: **Supplementary Information**.
- Full subcircuit constructs as GenBank: Zenodo **10.5281/zenodo.13247698** (“Subcircuit genome files”).
- Source data provided with the paper; additional data on request from corresponding author (C. A. Voigt).
- Cello 2.1 and MD5 simulation repositories linked in Code availability.

**Local raw snapshot** for this wiki paper:

| Asset | Path |
|---|---|
| Paper PDF | `raw/pmid-39317847/paper.pdf` |
| Supplemental PDF | `raw/pmid-39317847/supplemental.pdf` |
| Extracted text | `raw/pmid-39317847/text/` |
| Zenodo GenBank (70× `plJAI*.gb`) | `raw/pmid-39317847/zenodo-13247698/` |
| Inventory | `raw/pmid-39317847/inventory/` (`plasmids.json`, `unique_parts.json`, `summary.json`) |

Inventory snapshot (deterministic parse of Zenodo GenBank): **70** plasmids, **261** unique sequence-bearing parts (excluding source/primer_bind), with Resources-hint counts dominated by CDS/promoter/terminator annotations plus many `other`/`misc_feature` entries.

## Supplemental map (priority source for details)

High-value supplemental sections for later ingest (TOC in `text/supplemental.md`):

| Item | Role for wiki |
|---|---|
| Supplementary Tables 1–2 | Repressor/promoter names and sources |
| Supplementary Tables 3–7 | Gate/sensor/communication parameters (characterization, not sequence) |
| Supplementary Tables 8–10 | Strain lists |
| Supplementary Table 11 | Part DNA sequences (text); still prefer GenBank for wiki `sequence` fields |
| Supplementary Fig. 16 | Plasmid maps / which constructs go where |
| Gate + Subcircuit Datasheets | Per-gate / per-subcircuit behavior |
| Supplementary Methods | Construction details |

## Library pages under this paper

Paper-local wiki tree: `wiki/papers/pmid-39317847/`.

| Folder | Status |
|---|---|
| `paper.md` | Ingested (this page) |
| `plasmids/` | Inventory ingest: **70** pages from `plasmids.json` |
| `promoters/`, `rbs/`, `cds/`, `terminators/`, `ncrna/`, `other/` | Inventory ingest: **143** parts (`cds` 37, `promoter` 27, `terminator` 12, `rbs` 2, `ncrna` 1, `other` ≥25 bp 64). Short `<25 bp` other features skipped. |
| `proteins/`, `rna/`, `complexes/` | Not yet ingested |
| `chassis/`, `media/`, `chemicals/` | Not yet ingested |

Part/plasmid pages are inventory-derived (sequences from GenBank). Supplemental/paper narrative enrichment (activators, strain maps, Resources-quality descriptions) is still pending.

Per `SCHEMA.md` / `AGENTS.md`, parts are **unique within this PMID only**; the same DNA may appear again under other papers as separate pages. Nucleic-acid `sequence` values must come from GenBank/inventory, not PDF OCR.

## Flags / open questions for later ingest

- **Addgene:** Data availability emphasizes Supplemental + Zenodo GenBank; explicit Addgene deposit IDs were not found in the extracted Data availability section — flag until confirmed from supplemental or other sources.
- **Figure-only wiring:** detailed gate wiring in figures may not be fully recoverable from captions alone; do not invent topology from figure pixels.
- **Part naming conflicts:** GenBank `/label` values may differ from JR# / paper names — record both via `aliases` and `flags` when ingesting parts.
- **Supplementary Table 11 vs Zenodo:** if a part appears only in the table text and not in inventory, leave `sequence` empty and flag rather than pasting from PDF.

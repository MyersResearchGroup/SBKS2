# SBKS2 Wiki Schema

This document is the **data contract** for the Markdown wiki. Agents must follow it when creating or updating pages. The pilot export target is the blank Resources Excel template (`Blank Resources.xlsm` / Excel-to-SBOL).

## Goals

- Curate literature-backed part libraries as Markdown + YAML.
- Export YAML fields into Resources tabs for SynBioSuite / SynBioHub / SeqImprove.
- Keep each **paper’s library independent** of other papers.

## Paper-scoped identity

- **Parts are unique within one paper**, not globally across the wiki.
- The same sequence or name **may be duplicated** as separate pages under different papers.
- Primary lookup scope for create-vs-update is **the current paper’s directory only**.
- `sequence_sha256` is stored for within-paper dedupe, Excel/SBOL integrity, and optional later cross-paper “same sequence” links. It is **not** a global merge key during ingest.

### Within one paper

- Deduplicate DNA parts by `sequence_sha256` (normalized uppercase DNA sequence).
- Near-identical sequences (e.g. 1–2 bp differences) are **separate** pages; optionally set `variant_of` to another id in the **same** paper.
- Name-only / missing sequence: do not invent DNA; leave `sequence` empty and add a flag.

### Identifiers

- Paper id: `pmid-<PMID>` (pilot: `pmid-39317847`).
- Part id (paper-local): `pmid-<PMID>/<TAB>-<NNN>`  
  Examples: `pmid-39317847/CDS-001`, `pmid-39317847/PROMOTER-003`.
- Plasmid id: `pmid-<PMID>/PLASMID-<stem>`  
  Example: `pmid-39317847/PLASMID-plJAI242`.

## Directory layout

```text
wiki/
  index.md
  log.md
  papers/
    pmid-<PMID>/
      paper.md
      promoters/
      rbs/
      cds/
      terminators/
      ncrna/
      other/
      proteins/
      rna/
      complexes/
      chassis/
      media/
      chemicals/
      plasmids/
```

Pilot paper path: `wiki/papers/pmid-39317847/`.

## Source files (raw)

Immutable / derived inputs live under `raw/pmid-<PMID>/` (see that tree’s `metadata.json`). Do not edit raw GenBank or PDFs in place.

**Naming / biology priority:** supplemental tables → supplemental figures/datasheets → supplemental methods → paper main text.  
**GenBank / inventory:** confirmation of sequences only; GenBank feature labels are aliases when a supplemental name exists.

## Shared YAML fields (Resources-aligned)

Use these on resource pages unless noted. Map to Resources columns of the same meaning.

| YAML field | Resources column | Required | Notes |
|---|---|---|---|
| `name` | `* Name` | yes | Primary display name for this paper |
| `id` | `* ID` | yes | Paper-local stable id |
| `previous_version_uri` | Previous Version (URI) | no | |
| `description` | `* Description` | yes | Short; expand in Markdown body |
| `data_source` | Data Source | no | e.g. Zenodo DOI, Addgene, supplemental table |
| `pubmed_id` | PubMed ID | yes | Owning paper PMID |
| `doi` | DOI | no | Paper DOI |
| `sequence` | Sequence | when DNA/RNA/protein seq known | From GenBank/inventory only for nucleic acids |
| `length_bp` | Length (bp) | when known | |
| `length_nt` | Length (nt) | RNA tabs | |
| `length_aa` | Length (aa) | protein tab | |
| `source_organism` | Source Organism | no | Prefer Resources `organism_terms` names |
| `resources_tab` | (wiki-only) | yes | `promoter` / `rbs` / `cds` / … |
| `sequence_sha256` | (wiki-only) | when `sequence` set | SHA-256 of normalized sequence |
| `aliases` | (wiki-only) | no | Other names used **in this paper** |
| `genbank_files` | (wiki-only) | no | e.g. `plJAI242.gb` |
| `flags` | (wiki-only) | no | List of uncertainty / conflict tags |

### Type-specific fields

| Tab / folder | Extra YAML |
|---|---|
| `promoter` | `activators`, `repressors` (paper-local ids or unresolved names) |
| `rbs` | — |
| `cds` | `encodes_for`, `translate_to_protein` |
| `terminator` | — |
| `ncrna` | `encodes_for`, `translate_to_rna` |
| `other` | `role` (Sequence Ontology label/URI from Resources `ontology_terms`) |
| `protein` | `degrades` |
| `rna` | `degrades` |
| `complex` | `component_ids`, `degrades` |
| `chemicals` | `pubchem_id`, `degrades` |
| `chassis` | — |
| `media` | — |

## Page types

### `paper.md`

Path: `wiki/papers/pmid-<PMID>/paper.md`

```yaml
---
pmid: "39317847"
doi: "10.1038/s41589-024-01730-1"
title: "..."
authors: []
journal: "Nature Chemical Biology"
zenodo_doi: "10.5281/zenodo.13247698"
raw_dir: "raw/pmid-39317847"
---
```

Body: summary, design overview, links to important parts/plasmids, open questions.

### Part pages (`promoters/`, `rbs/`, `cds/`, …)

One Markdown file per part. Prefer filenames derived from `id` (e.g. `CDS-001.md`).

Body sections (recommended):

- Context in this paper
- Provenance (supplemental table/figure, paper page, GenBank feature)
- Relationships (regulators, hosts, plasmids)
- Flags

### `plasmids/` (not a Resources tab)

Construct / GenBank records for this paper only.

```yaml
---
name: "plJAI242"
id: "pmid-39317847/PLASMID-plJAI242"
pubmed_id: "39317847"
file: "plJAI242.gb"
locus: "..."
length_bp: 0
topology: "circular"
sequence_sha256: "..."
part_ids: []  # paper-local part ids featured on this plasmid
---
```

### `index.md`

Repo-wide catalog of pages. Each entry should include at least: `pubmed_id` / paper id, `resources_tab` or `paper`/`plasmid`, `id`, `name`, relative path, and `sequence_sha256` when present.

### `log.md`

Append-only. Each ingest/lint entry: timestamp, paper id, summary of pages created/updated, flags raised.

## Body vs sequence rules

- Do not invent sequences.
- Prefer storing nucleic-acid sequences in YAML from `raw/.../inventory` / `.gb` files.
- Avoid pasting huge sequences only in the body if they are already in frontmatter.
- Figure pixel OCR is out of scope; use captions/text and GenBank instead.

## Controlled vocabularies

- Roles / organism names should match the Resources workbook hidden sheets `ontology_terms` and `organism_terms` when exporting.
- SBOL object mapping for tabs is defined in that workbook’s `Init` / `column_definitions` sheets (SBOL2).

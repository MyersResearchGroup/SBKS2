# Wiki log

Append-only record of ingest and lint operations.

## 2026-12-08 — scaffold

- Created wiki schema (`SCHEMA.md`), agent instructions (`AGENTS.md`), and empty paper-scoped tree for `pmid-39317847`.
- No part/plasmid pages ingested yet.

## 2026-12-08 — ingest step 1 (`pmid-39317847` paper.md)

- Updated `wiki/papers/pmid-39317847/paper.md` with summary, chassis/media/parts context, data/code availability, supplemental map, and ingest flags.
- Sources: supplemental TOC + paper text (priority supplemental → paper); inventory counts for local GenBank snapshot only; no part/plasmid pages created yet.
- Flags noted: Addgene IDs not in Data availability extract; part/plasmid ingest still pending.

## 2026-12-08 — ingest steps 2–4 (`pmid-39317847` plasmids + parts + index)

- Ran `scripts/ingest_inventory_to_wiki.py` (deterministic inventory → wiki).
- Created **70** plasmid pages under `plasmids/` from `inventory/plasmids.json`, with `part_ids` links to ingested parts.
- Created **143** part pages: cds 37, promoters 27, terminators 12, rbs 2, ncrna 1, other 64 (≥25 bp). Skipped 118 short `other` features (<25 bp).
- Rewrote `wiki/index.md` catalog for this paper’s pages.
- Updated `paper.md` library status. Narrative enrichment from supplemental/paper still pending (`narrative-enrichment-pending` flags).


## 2026-12-08 — independent enrich + Resources export (`pmid-39317847`)

- Removed all use of external hand-curated Excel; pipeline uses paper Methods/text + Zenodo GenBank/inventory only.
- Context pages: chassis 3, media 2, chemicals 16.
- Protein pages from GenBank CDS `/translation`: 28.
- Exported `exports/pmid-39317847/Resources_from_wiki.xlsm`.

## 2026-12-09 — supplemental naming priority (`pmid-39317847`)

- Updated AGENTS/SCHEMA: supplemental tiers 1–3 for names/biology; GenBank confirmation-only for sequences (labels → aliases).
- Added `scripts/apply_supplemental_names.py` to parse Supplemental Tables 1 & 11 and remap wiki part names by sequence match.
- Applied supplemental names: 64 existing parts renamed/confirmed; 25 GenBank-confirmed supplemental parts added (promoters/RBS/terminators/CDS).
- Table 1 JR↔PJR repressors linked on matching promoters; GenBank labels retained as aliases.
- Re-exported `exports/pmid-39317847/Resources_from_wiki.xlsm`

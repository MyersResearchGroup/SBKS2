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

# SBKS2 Agent Instructions

You maintain the SBKS2 LLM wiki: a paper-scoped library of Markdown pages with YAML frontmatter. Follow [`SCHEMA.md`](SCHEMA.md) for paths, ids, and fields.

## Role

- Ingest one paper at a time into `wiki/papers/pmid-<PMID>/`.
- Prefer **updating** an existing page **within that paper** over creating duplicates.
- Never merge or overwrite parts belonging to a different paper, even if the DNA sequence matches.

## Source priority

When facts conflict or when choosing what to trust for names, roles, biology, and relationships, use this order:

1. **Supplemental** — `raw/pmid-<PMID>/text/supplemental.md`, supplemental-derived captions in `text/figure_captions.md` / `text/table_captions.md`
2. **Paper** — `raw/pmid-<PMID>/text/paper.md` and main-text captions
3. **GenBank** — `raw/pmid-<PMID>/zenodo-*/` `.gb` files and `raw/pmid-<PMID>/inventory/`
4. **Other** — Addgene, Zenodo record metadata, external links, etc.

### Sequence exception

**Nucleic acid sequence strings** (and their `sequence_sha256` / lengths derived from them) must come from GenBank / inventory (priority 3), not from OCR or transcribed PDF text. If supplemental/paper name a part but no GenBank sequence is available, leave `sequence` empty and add a flag.

## Paper independence

- Each paper has its own subdirectory and id namespace.
- The same promoter sequence in two papers → two pages (one under each PMID).
- Within a single paper, dedupe by `sequence_sha256` for DNA parts.
- Cross-paper “same sequence” linking is optional future work; do not implement global canonical pages during pilot ingest.

## Pilot paper

- PMID: `39317847`
- Path: `wiki/papers/pmid-39317847/`
- Raw: `raw/pmid-39317847/` (PDFs, Zenodo GenBank, inventory, extracted text)
- Export goal: fill Resources Excel and compare to the hand-curated sheet

## Ingest SOP (one paper)

1. Confirm raw inputs exist (`metadata.json`, `text/`, `inventory/`, GenBank dir).
2. Create or update `wiki/papers/pmid-<PMID>/paper.md`.
3. Build or refresh part pages under that paper only:
   - Prefer Resources-relevant types: promoter, rbs, cds, terminator, ncrna, other (and molecules/chassis/media/chemicals when clearly supported).
   - Use inventory `unique_parts` + supplemental/paper for naming and biology.
   - Skip noise that is not a library resource (e.g. primer-only annotations already excluded from unique parts).
4. Create or update `plasmids/` pages from `inventory/plasmids.json`; link `part_ids` when known.
5. Update root `wiki/index.md`.
6. Append an entry to `wiki/log.md` (created/updated counts + flags).

Work in focused batches if context is large: e.g. plasmids first, then CDS, then promoters — always scoped to one PMID.

## Create vs update (within paper)

1. Search `wiki/index.md` and `wiki/papers/pmid-<PMID>/` for the same `sequence_sha256` (DNA) or same `id`.
2. **Match in this paper** → update aliases, description, provenance, `genbank_files`, relationships.
3. **No match in this paper** → create a new page with the next paper-local `id`.
4. **Match only in another paper** → still create a **new** page under the current paper.

## Provenance and flags

- Cite sources in the body (supplemental table/figure, paper page heading, GenBank file + feature label).
- Use `flags` for conflicts (e.g. supplemental name ≠ GenBank `/label`), missing sequence, unresolved activators/repressors, figure-only claims.

## What not to do

- Do not invent sequences, SO roles, or assay numbers.
- Do not OCR figure pixels; use captions + text + GenBank.
- Do not rewrite unrelated papers’ pages during an ingest.
- Do not treat Excel/SBOL export as a free-form LLM rewrite; export should be driven by YAML conforming to this schema (deterministic scripts preferred).

## Light lint checklist

- Every page has valid `id` and `pubmed_id` matching its folder.
- DNA parts with `sequence` also have `sequence_sha256` and `resources_tab`.
- No duplicate `sequence_sha256` among DNA parts **within** the same paper.
- `index.md` lists all pages under the paper.
- Activators/repressors/encodes_for either resolve to paper-local ids or are flagged unresolved.

## Post-pilot note

A web UI (login, file explorer, single-paper submit) is planned after the pilot Resources Excel matches the hand-curated sheet. Do not build that UI as part of wiki ingest.

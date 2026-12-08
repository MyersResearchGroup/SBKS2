#!/usr/bin/env python3
"""Generate paper-scoped wiki pages from GenBank inventory (deterministic).

Creates plasmid + part pages under wiki/papers/pmid-<PMID>/ from
inventory/plasmids.json and inventory/unique_parts.json, then rewrites
wiki/index.md for that paper's inventory-backed pages.

Narrative enrichment from supplemental/paper is left to later LLM passes.
Sequences come only from the inventory.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

PMID = "39317847"
PAPER_DOI = "10.1038/s41589-024-01730-1"
ZENODO_DOI = "10.5281/zenodo.13247698"
DATA_SOURCE = f"Zenodo {ZENODO_DOI}"

TAB_PRIORITY = ("cds", "promoter", "terminator", "rbs", "ncrna", "other")

TAB_META = {
    "cds": {"folder": "cds", "prefix": "CDS", "resources_tab": "cds"},
    "promoter": {"folder": "promoters", "prefix": "PROMOTER", "resources_tab": "promoter"},
    "terminator": {"folder": "terminators", "prefix": "TERMINATOR", "resources_tab": "terminator"},
    "rbs": {"folder": "rbs", "prefix": "RBS", "resources_tab": "rbs"},
    "ncrna": {"folder": "ncrna", "prefix": "NCRNA", "resources_tab": "ncrna"},
    "other": {"folder": "other", "prefix": "OTHER", "resources_tab": "other"},
}


def yaml_scalar(value) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return str(value)
    text = str(value)
    escaped = text.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def dump_frontmatter(fields: dict) -> str:
    lines = ["---"]
    for key, value in fields.items():
        if value is None:
            continue
        if isinstance(value, list):
            if not value:
                lines.append(f"{key}: []")
            elif all(isinstance(v, str) for v in value):
                lines.append(f"{key}:")
                for item in value:
                    lines.append(f"  - {yaml_scalar(item)}")
            else:
                lines.append(f"{key}:")
                for item in value:
                    if isinstance(item, dict):
                        lines.append(f"  - {yaml_scalar(json.dumps(item, separators=(',', ':')))}")
                    else:
                        lines.append(f"  - {yaml_scalar(item)}")
        else:
            lines.append(f"{key}: {yaml_scalar(value)}")
    lines.append("---")
    return "\n".join(lines) + "\n"


def assign_tab(part: dict) -> str:
    hints = part.get("resources_tab_hints") or []
    types = set(part.get("types") or [])
    if "cds" in hints or "CDS" in types:
        return "cds"
    if "promoter" in hints or "promoter" in types:
        return "promoter"
    if "terminator" in hints or "terminator" in types:
        return "terminator"
    if "rbs" in hints or "RBS" in types or "ribosome_entry_site" in types:
        return "rbs"
    if "ncrna" in hints or types.intersection({"ncRNA", "misc_RNA", "tRNA"}):
        return "ncrna"
    return "other"


def primary_name(part: dict) -> str:
    names = [n for n in (part.get("names") or []) if n and str(n).strip()]
    if not names:
        return f"unnamed_{part['sequence_sha256'][:8]}"
    # Prefer longer descriptive names over single-letter gene tags when available.
    ranked = sorted(names, key=lambda n: (-len(n), n.lower()))
    for name in ranked:
        if len(name) > 2:
            return name
    return names[0]


def safe_filename(stem: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", stem)


def write_page(path: Path, frontmatter: dict, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(dump_frontmatter(frontmatter) + "\n" + body.rstrip() + "\n")


def ingest_parts(unique_parts: list[dict], out_root: Path, min_other_bp: int) -> tuple[list[dict], dict[str, str]]:
    """Return (page records, sequence_sha256 -> part id)."""
    counters = {tab: 0 for tab in TAB_META}
    pages: list[dict] = []
    hash_to_id: dict[str, str] = {}
    skipped_short_other = 0

    # Stable order: by tab priority then name then hash
    decorated = []
    for part in unique_parts:
        tab = assign_tab(part)
        if tab == "other" and part.get("length_bp", 0) < min_other_bp:
            skipped_short_other += 1
            continue
        decorated.append((TAB_PRIORITY.index(tab), primary_name(part).lower(), part["sequence_sha256"], part, tab))
    decorated.sort()

    for _, _, digest, part, tab in decorated:
        counters[tab] += 1
        meta = TAB_META[tab]
        local_num = f"{counters[tab]:03d}"
        part_id = f"pmid-{PMID}/{meta['prefix']}-{local_num}"
        name = primary_name(part)
        aliases = [n for n in (part.get("names") or []) if n and n != name]
        genbank_files = sorted({occ["source_file"] for occ in part.get("occurrences") or []})
        types = part.get("types") or []
        flags = ["inventory-derived", "narrative-enrichment-pending"]
        if tab == "other" and part.get("length_bp", 0) < 50:
            flags.append("short-other-feature")

        folder = meta["folder"]
        filename = f"{meta['prefix']}-{local_num}.md"
        rel_path = f"papers/pmid-{PMID}/{folder}/{filename}"
        abs_path = out_root / folder / filename

        description = (
            f"Inventory-derived {tab} feature from Zenodo GenBank for PMID {PMID}. "
            f"GenBank feature types observed: {', '.join(types) if types else 'n/a'}."
        )

        frontmatter = {
            "name": name,
            "id": part_id,
            "description": description,
            "data_source": DATA_SOURCE,
            "pubmed_id": PMID,
            "doi": PAPER_DOI,
            "source_organism": "Synthetic",
            "resources_tab": meta["resources_tab"],
            "sequence": part["sequence"],
            "length_bp": part["length_bp"],
            "sequence_sha256": digest,
            "aliases": aliases,
            "genbank_files": genbank_files,
            "flags": flags,
            "occurrence_count": part.get("occurrence_count", len(part.get("occurrences") or [])),
            "genbank_feature_types": types,
        }
        if tab == "other":
            frontmatter["role"] = types[0] if types else "misc_feature"

        occ_lines = []
        for occ in (part.get("occurrences") or [])[:20]:
            occ_lines.append(
                f"- `{occ.get('source_file')}` {occ.get('type')} "
                f"{occ.get('name') or ''} @ `{occ.get('location')}`".rstrip()
            )
        if len(part.get("occurrences") or []) > 20:
            occ_lines.append(f"- … {len(part['occurrences']) - 20} more occurrences")

        body = f"""# {name}

Paper-local part page generated from `raw/pmid-{PMID}/inventory/unique_parts.json`.

## Provenance

- Sequence source: Zenodo GenBank / inventory (`sequence_sha256`=`{digest[:12]}…`)
- Literature naming/context: not yet merged from supplemental/paper (see flags)

## Occurrences in this paper's GenBank set

{chr(10).join(occ_lines) if occ_lines else '_No occurrence list._'}
"""
        write_page(abs_path, frontmatter, body)
        hash_to_id[digest] = part_id
        pages.append(
            {
                "paper": f"pmid-{PMID}",
                "type": meta["resources_tab"],
                "id": part_id,
                "name": name,
                "path": rel_path,
                "sequence_sha256": digest,
            }
        )

    print(f"Parts written: {len(pages)}; skipped short other (<{min_other_bp} bp): {skipped_short_other}")
    print("Counts by tab:", {k: counters[k] for k in TAB_PRIORITY})
    return pages, hash_to_id


def build_plasmid_part_links(
    unique_parts: list[dict], hash_to_id: dict[str, str]
) -> dict[str, list[str]]:
    file_to_parts: dict[str, set[str]] = defaultdict(set)
    for part in unique_parts:
        digest = part["sequence_sha256"]
        part_id = hash_to_id.get(digest)
        if not part_id:
            continue
        for occ in part.get("occurrences") or []:
            file_to_parts[occ["source_file"]].add(part_id)
    return {k: sorted(v) for k, v in file_to_parts.items()}


def ingest_plasmids(
    plasmids: list[dict], out_root: Path, file_to_part_ids: dict[str, list[str]]
) -> list[dict]:
    pages: list[dict] = []
    for plasmid in sorted(plasmids, key=lambda p: p["file"]):
        stem = Path(plasmid["file"]).stem
        plasmid_id = f"pmid-{PMID}/PLASMID-{stem}"
        filename = f"{stem}.md"
        rel_path = f"papers/pmid-{PMID}/plasmids/{filename}"
        abs_path = out_root / "plasmids" / filename
        part_ids = file_to_part_ids.get(plasmid["file"], [])
        name = stem
        frontmatter = {
            "name": name,
            "id": plasmid_id,
            "description": plasmid.get("definition") or f"Zenodo GenBank construct {stem}",
            "data_source": DATA_SOURCE,
            "pubmed_id": PMID,
            "doi": PAPER_DOI,
            "file": plasmid["file"],
            "locus": plasmid.get("locus") or plasmid.get("name"),
            "length_bp": plasmid.get("length_bp"),
            "topology": plasmid.get("topology"),
            "molecule_type": plasmid.get("molecule_type"),
            "organism": plasmid.get("organism"),
            "sequence_sha256": plasmid.get("sequence_sha256"),
            "feature_count": plasmid.get("feature_count"),
            "part_ids": part_ids,
            "flags": ["inventory-derived", "narrative-enrichment-pending"],
        }
        body = f"""# {name}

Plasmid/construct page generated from `raw/pmid-{PMID}/inventory/plasmids.json`.

## Provenance

- GenBank file: `raw/pmid-{PMID}/zenodo-13247698/{plasmid["file"]}`
- Zenodo record: `{ZENODO_DOI}`
- Locus: `{frontmatter["locus"]}`
- Length: {frontmatter["length_bp"]} bp ({frontmatter["topology"]})

## Linked inventory parts

{chr(10).join(f"- `{pid}`" for pid in part_ids) if part_ids else "_No linked Resources-style parts after filtering._"}

Strain/subcircuit narrative mapping from supplemental figures/tables is pending.
"""
        write_page(abs_path, frontmatter, body)
        pages.append(
            {
                "paper": f"pmid-{PMID}",
                "type": "plasmid",
                "id": plasmid_id,
                "name": name,
                "path": rel_path,
                "sequence_sha256": plasmid.get("sequence_sha256") or "",
            }
        )
    print(f"Plasmids written: {len(pages)}")
    return pages


def rewrite_index(index_path: Path, paper_page: dict, inventory_pages: list[dict]) -> None:
    header = """# Wiki index

Catalog of SBKS2 wiki pages. Updated on each ingest.

| paper | type | id | name | path | sequence_sha256 |
|---|---|---|---|---|---|
"""
    rows = [paper_page] + sorted(inventory_pages, key=lambda r: (r["type"], r["id"]))
    lines = [header.rstrip()]
    for row in rows:
        sha = row.get("sequence_sha256") or ""
        short = sha[:12] + "…" if len(sha) > 12 else sha
        # escape pipes in names
        name = str(row["name"]).replace("|", "\\|")
        lines.append(
            f"| {row['paper']} | {row['type']} | {row['id']} | {name} | {row['path']} | {short} |"
        )
    index_path.write_text("\n".join(lines) + "\n")


def clear_gitkeeps(out_root: Path) -> None:
    for path in out_root.rglob(".gitkeep"):
        # keep gitkeep only if directory otherwise empty of md files
        if any(path.parent.glob("*.md")):
            path.unlink()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pmid", default=PMID)
    parser.add_argument(
        "--inventory-dir",
        type=Path,
        default=Path(f"raw/pmid-{PMID}/inventory"),
    )
    parser.add_argument(
        "--wiki-paper-dir",
        type=Path,
        default=Path(f"wiki/papers/pmid-{PMID}"),
    )
    parser.add_argument(
        "--min-other-bp",
        type=int,
        default=25,
        help="Skip resources_tab=other parts shorter than this (scars/spacers)",
    )
    args = parser.parse_args()
    if args.pmid != PMID:
        raise SystemExit("This pilot script is hard-coded for pmid-39317847 metadata constants.")

    plasmids = json.loads((args.inventory_dir / "plasmids.json").read_text())
    unique_parts = json.loads((args.inventory_dir / "unique_parts.json").read_text())

    part_pages, hash_to_id = ingest_parts(unique_parts, args.wiki_paper_dir, args.min_other_bp)
    file_to_parts = build_plasmid_part_links(unique_parts, hash_to_id)
    plasmid_pages = ingest_plasmids(plasmids, args.wiki_paper_dir, file_to_parts)
    clear_gitkeeps(args.wiki_paper_dir)

    paper_row = {
        "paper": f"pmid-{PMID}",
        "type": "paper",
        "id": f"pmid-{PMID}",
        "name": "Partitioning of a 2-bit hash function across 66 communicating cells",
        "path": f"papers/pmid-{PMID}/paper.md",
        "sequence_sha256": "",
    }
    rewrite_index(Path("wiki/index.md"), paper_row, part_pages + plasmid_pages)

    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "plasmids": len(plasmid_pages),
        "parts": len(part_pages),
        "min_other_bp": args.min_other_bp,
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

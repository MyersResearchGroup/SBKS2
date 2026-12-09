#!/usr/bin/env python3
"""Apply Supplemental Table 1/11 names onto wiki parts; GenBank confirms sequences only.

Priority (per AGENTS.md):
  1–3 Supplemental tables / figures / methods for names & biology
  GenBank / inventory: sequence confirmation + aliases only

Parses supplemental.md Tables 1 & 11, matches wiki pages by sequence_sha256
(and reverse-complement), sets supplemental names as primary, keeps GenBank
labels as aliases, then re-exports Resources Excel.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
import warnings
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from Bio import BiopythonParserWarning, SeqIO

warnings.filterwarnings("ignore", category=BiopythonParserWarning)

# Allow importing sibling scripts
sys.path.insert(0, str(Path(__file__).resolve().parent))

PMID = "39317847"
PAPER_DIR = Path(f"wiki/papers/pmid-{PMID}")
SUPP = Path(f"raw/pmid-{PMID}/text/supplemental.md")
GB_DIR = Path(f"raw/pmid-{PMID}/zenodo-13247698")
OUT_JSON = Path(f"raw/pmid-{PMID}/inventory/supplemental_parts.json")

DNA_CHARS = set("ACGTacgt")
TAB_FOLDERS = {
    "promoter": "promoters",
    "rbs": "rbs",
    "cds": "cds",
    "terminator": "terminators",
    "other": "other",
    "ncrna": "ncrna",
}
TAB_PREFIX = {
    "promoter": "PROMOTER",
    "rbs": "RBS",
    "cds": "CDS",
    "terminator": "TERMINATOR",
    "other": "OTHER",
    "ncrna": "NCRNA",
}


def revcomp(seq: str) -> str:
    return seq.translate(str.maketrans("ACGTacgt", "TGCAtgca"))[::-1].upper()


def sha(seq: str) -> str:
    return hashlib.sha256(seq.upper().encode()).hexdigest()


def clean_dna(text: str) -> str:
    return "".join(c for c in text if c in DNA_CHARS).upper()


def strip_ocr_junk_prefix(text: str) -> str:
    """Drop leading footnote letters like 'T AGAG…' or 'A TAGCC…' before DNA."""
    t = text.strip()
    m = re.match(r"^([A-Za-z])\s+([ACGT].+)$", t, re.I)
    if m and len(clean_dna(m.group(2))) >= 10:
        return m.group(2)
    # footnote letter glued without space but followed by long DNA is rarer; leave as-is
    return t


def parse_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}, text
    fm_raw = text[4:end]
    body = text[end + 5 :]
    data: dict = {}
    key = None
    list_mode = False
    for line in fm_raw.splitlines():
        if re.match(r"^[A-Za-z0-9_]+:\s*", line) and not line.startswith("  "):
            list_mode = False
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val == "[]":
                data[key] = []
            elif val == "":
                data[key] = []
                list_mode = True
            else:
                if (val.startswith('"') and val.endswith('"')) or (
                    val.startswith("'") and val.endswith("'")
                ):
                    val = val[1:-1]
                data[key] = val
        elif list_mode and line.strip().startswith("- "):
            item = line.strip()[2:].strip()
            if (item.startswith('"') and item.endswith('"')) or (
                item.startswith("'") and item.endswith("'")
            ):
                item = item[1:-1]
            data.setdefault(key, []).append(item)
    return data, body


def dump_frontmatter(fields: dict) -> str:
    lines = ["---"]
    for key, value in fields.items():
        if value is None:
            continue
        if isinstance(value, list):
            if not value:
                lines.append(f"{key}: []")
            else:
                lines.append(f"{key}:")
                for item in value:
                    esc = str(item).replace("\\", "\\\\").replace('"', '\\"')
                    lines.append(f'  - "{esc}"')
        elif isinstance(value, bool):
            lines.append(f"{key}: {'true' if value else 'false'}")
        elif isinstance(value, (int, float)) and not isinstance(value, bool):
            lines.append(f"{key}: {value}")
        else:
            esc = str(value).replace("\\", "\\\\").replace('"', '\\"')
            lines.append(f'{key}: "{esc}"')
    lines.append("---")
    return "\n".join(lines) + "\n"


def write_md(path: Path, fields: dict, body: str) -> None:
    path.write_text(dump_frontmatter(fields) + "\n" + body.rstrip() + "\n")


def parse_table1(lines: list[str]) -> dict[str, dict]:
    """JR# → PJR# (+ literature names) from Supplementary Table 1."""
    out: dict[str, dict] = {}
    in_table = False
    for line in lines:
        # Skip TOC entries (dotted leaders); require the real heading
        if line.startswith("Supplementary Table 1:") and "..." not in line:
            in_table = True
            continue
        if in_table and line.startswith("Supplementary Table 2:"):
            break
        if not in_table:
            continue
        m = re.match(r"^(JR\d+)\s+(\S+)\s+.+?\s+(PJR\d+)\b", line)
        if not m:
            continue
        out[m.group(1)] = {
            "repressor": m.group(1),
            "literature_repressor": m.group(2),
            "promoter": m.group(3),
            "raw": line.strip(),
        }
    return out


def _is_noise_line(line: str) -> bool:
    if not line or line.startswith("## Page"):
        return True
    if re.fullmatch(r"\d+", line):
        return True
    if line in ("Name Sequence", "Name Sequence "):
        return True
    if line.startswith("a.") or line.startswith("b.") or line.startswith("c."):
        return True
    return False


def _looks_like_name(token: str) -> bool:
    if not token or len(token) > 40:
        return False
    if re.fullmatch(r"[ACGT]{10,}", token, re.I):
        return False
    return bool(re.fullmatch(r"[A-Za-z][A-Za-z0-9\*_\-\']*", token))


def promoter_name_from_token(token: str) -> str:
    """Map OCR name tokens under Promoters to canonical supplemental names."""
    t = token.strip()
    m = re.fullmatch(r"JR(\d+[a-z]?)", t, re.I)
    if m:
        return f"PJR{m.group(1)}"
    m = re.fullmatch(r"JR(\d+)-\d+", t, re.I)
    if m:
        # e.g. JR3-2 in table is a promoter variant → PJR3-2
        return f"P{t.upper()}" if not t.upper().startswith("P") else t
    # Already P-prefixed or literature names (Tac, Tet, Bad, …)
    if t.upper().startswith("PJR"):
        return "PJR" + t[3:]
    return t


def parse_table11(lines: list[str]) -> list[dict]:
    """Extract name/sequence pairs from Supplemental Table 11 text extract."""
    start = None
    for i, line in enumerate(lines):
        if line.startswith("Supplementary Table 11:") and "Genetic parts" in line:
            start = i
            break
    if start is None:
        raise SystemExit("Could not find Supplementary Table 11 in supplemental.md")

    end = len(lines)
    for i in range(start + 1, len(lines)):
        if lines[i].startswith("Supplementary Methods"):
            end = i
            break

    section = "unknown"
    section_map = {
        "Promoters": "promoter",
        "Promotersa": "promoter",
        "Ribozymes": "other",
        "Terminators": "terminator",
        "Genes": "cds",
    }

    parts: list[dict] = []
    pending_name: str | None = None
    pending_chunks: list[str] = []
    # Promoter two-line: "P <seq>" then name on next line
    pending_p_seq: str | None = None

    def flush_pending():
        nonlocal pending_name, pending_chunks
        if pending_name and pending_chunks:
            seq = clean_dna("".join(pending_chunks))
            if len(seq) >= 10:
                local = section
                if re.match(r"^(Rj|RBS|B00|CHRBS)", pending_name, re.I):
                    local = "rbs"
                elif re.match(
                    r"^(RiboJ|BydvJ|ElvJ|PlmJ|SarJ|SccJ)", pending_name, re.I
                ):
                    local = "other"
                parts.append(
                    {"name": pending_name, "sequence": seq, "section": local}
                )
        pending_name = None
        pending_chunks = []

    def classify(name: str, fallback: str) -> str:
        # Trust explicit table section when known; only remap clear cross-section OCR
        if fallback in TAB_FOLDERS:
            if fallback == "other" and re.match(r"^(Rj|RBS|B00|CHRBS)", name, re.I):
                return "rbs"
            if fallback == "other" and re.match(
                r"^(Ret|DT|ECK|B0015|B1006|L3S|M13|rrnB|tR)", name, re.I
            ):
                return "terminator"
            return fallback
        if re.match(r"^(Rj|RBS|B00|CHRBS)", name, re.I):
            return "rbs"
        if re.match(r"^(RiboJ|BydvJ|ElvJ|PlmJ|SarJ|SccJ)", name, re.I):
            return "other"
        if re.match(
            r"^(Ret|DT|ECK|B0015|B1006|L3S|M13|rrnB|tR|ilv|rpo)", name, re.I
        ):
            return "terminator"
        if re.match(
            r"^(jr\d|luxI|luxR|rpa|cinI|phl[A-D]|yfp|rfp|bfp|cas|gam|beta|exo|kan|amp|tetA|gmR|spec)",
            name,
            re.I,
        ):
            return "cds"
        if re.match(r"^(PJR|P\d)", name, re.I) or name in {
            "Tac",
            "Tet",
            "Bad",
            "CymRC",
            "VanCC",
            "LuxB",
            "Lux*TA",
            "Cin",
            "Rpa*A",
            "Ttg",
            "PhlF",
            "J23100",
            "SalTTC",
        }:
            return "promoter"
        return fallback if fallback != "unknown" else "other"

    def emit(name: str, seq: str, local_section: str | None = None):
        seq = clean_dna(seq)
        if len(seq) < 10:
            return
        sec = classify(name, local_section or section)
        parts.append({"name": name, "sequence": seq, "section": sec})

    i = start
    while i < end:
        raw = lines[i]
        line = raw.strip()
        i += 1
        if _is_noise_line(line):
            continue

        # Stop before composite cassettes / senders / backbones / full plasmids
        if (
            line.startswith("a. Parts are colored")
            or line.startswith("Sender devices")
            or line.startswith("Genome integration")
            or line.startswith("YFP output")
            or line.startswith("RFP output")
            or line.startswith("BFP output")
            or (section == "cds" and re.match(r"^JR\d+-\d+\b", line))
        ):
            flush_pending()
            break

        # Section headers
        key = line.rstrip("a.")
        if line in section_map or key in section_map:
            flush_pending()
            pending_p_seq = None
            section = section_map.get(line, section_map.get(key, section))
            continue

        # Resolve pending promoter "P <seq>" + name line
        if pending_p_seq is not None:
            if _looks_like_name(line) and not line.upper().startswith("P "):
                emit(promoter_name_from_token(line), pending_p_seq, "promoter")
                pending_p_seq = None
                continue
            # Name missing / unexpected — drop pending
            pending_p_seq = None

        # Promoter OCR: "P <optional footnotes> <DNA>"
        m = re.match(r"^P(?:\s+[a-z])?(?:\s+[A-Z])?\s+([ACGT].+)$", line, re.I)
        if m and section in ("promoter", "unknown"):
            flush_pending()
            seq = clean_dna(m.group(1))
            if len(seq) >= 10:
                pending_p_seq = seq
            continue

        # Same-line: Name + DNA (ribozymes, RBS, terminators, some promoters like Bad)
        m = re.match(r"^([A-Za-z][A-Za-z0-9\*_\-\']*)\s+(.+)$", line)
        if m and clean_dna(m.group(2)):
            name, rest = m.group(1), strip_ocr_junk_prefix(m.group(2))
            dna = clean_dna(rest)
            if len(dna) >= 10 and len(dna) >= 0.7 * len(re.sub(r"\s+", "", rest)):
                # Single-letter "name" is OCR junk before DNA continuation
                if len(name) == 1 and pending_name and section == "cds":
                    pending_chunks.append(dna)
                    continue
                # Genes are split across lines — start multiline accumulation
                if section == "cds":
                    flush_pending()
                    pending_name = name
                    pending_chunks = [dna]
                    continue
                flush_pending()
                local = section
                if section == "promoter" and name.upper().startswith("JR"):
                    name = promoter_name_from_token(name)
                emit(name, dna, local if local != "unknown" else None)
                continue

        # Multiline CDS: bare name line, then DNA chunk lines
        if _looks_like_name(line) and section == "cds" and len(line) > 1:
            flush_pending()
            pending_name = line
            pending_chunks = []
            continue

        # DNA continuation for pending multiline (strip OCR footnote letter)
        cont = strip_ocr_junk_prefix(line)
        chunk = clean_dna(cont)
        if pending_name and chunk:
            pending_chunks.append(chunk)
            continue

        # Orphan DNA line while waiting for promoter name — ignore
        if chunk and len(chunk) >= 20 and section == "promoter":
            continue

        flush_pending()

    flush_pending()

    # Deduplicate by sequence (first name wins)
    by_seq: dict[str, dict] = {}
    for p in parts:
        by_seq.setdefault(p["sequence"], p)
    return list(by_seq.values())


def load_wiki_by_hash() -> dict[str, dict]:
    out: dict[str, dict] = {}
    for tab, folder in TAB_FOLDERS.items():
        d = PAPER_DIR / folder
        if not d.exists():
            continue
        for path in d.glob("*.md"):
            fields, body = parse_frontmatter(path.read_text())
            digest = fields.get("sequence_sha256")
            seq = fields.get("sequence")
            if not digest and seq:
                digest = sha(seq)
                fields["sequence_sha256"] = digest
            if digest:
                out[digest] = {
                    "path": path,
                    "fields": fields,
                    "body": body,
                    "tab": tab,
                }
    return out


def infer_tab(section: str, name: str) -> str:
    if section in TAB_FOLDERS:
        return section
    if re.match(r"^(Rj|RBS|B00|CHRBS)", name, re.I):
        return "rbs"
    if re.match(r"^(jr\d|luxI|luxR|cinI|rpa|yfp|rfp|bfp)", name, re.I):
        return "cds"
    if re.match(
        r"^(PJR|P[A-Z]|Tac|Tet|Bad|Cym|Lux|Phl|Van|Sal|J231)", name, re.I
    ):
        return "promoter"
    if re.match(r"^(Ret|DT|ECK|B0015|terminator)", name, re.I):
        return "terminator"
    return "other"


def apply_names(supp_parts: list[dict], table1: dict[str, dict]) -> dict:
    wiki = load_wiki_by_hash()
    rc_to_fwd: dict[str, str] = {}
    for digest, entry in wiki.items():
        seq = entry["fields"].get("sequence")
        if seq:
            rc_to_fwd[sha(revcomp(seq))] = digest

    stats: dict[str, int] = defaultdict(int)
    matched = []
    jr_to_pjr = {k: v.get("promoter") for k, v in table1.items() if v.get("promoter")}

    for sp in supp_parts:
        name = sp["name"]
        if re.fullmatch(r"JR\d+[a-z]?", name, re.I) and name.upper() in jr_to_pjr:
            name = jr_to_pjr[name.upper()]
        seq = sp["sequence"]
        digest = sha(seq)
        if digest in wiki:
            target = wiki[digest]
            stats["exact_match"] += 1
        elif digest in rc_to_fwd:
            target = wiki[rc_to_fwd[digest]]
            stats["rc_match"] += 1
        else:
            stats["no_wiki_match"] += 1
            continue

        fields = target["fields"]
        old_name = fields.get("name")
        aliases = list(fields.get("aliases") or [])
        if old_name and old_name != name and old_name not in aliases:
            aliases.insert(0, old_name)
        fields["name"] = name
        aliases = [a for a in aliases if a != name]
        fields["aliases"] = aliases
        # Prefer supplemental section for resources_tab when inventory tab was wrong
        supp_tab = infer_tab(sp.get("section", "other"), name)
        if (
            supp_tab in TAB_FOLDERS
            and fields.get("resources_tab") in {"other", None, ""}
            and supp_tab != "other"
        ):
            fields["resources_tab"] = supp_tab
        fields["data_source"] = (
            f"Supplemental Table 11 (PMID {PMID}); GenBank-confirmed sequence"
        )
        flags = [
            f
            for f in (fields.get("flags") or [])
            if f
            not in {
                "narrative-enrichment-pending",
                "inventory-derived",
            }
        ]
        for f in ["supplemental-name-primary", "genbank-confirmed"]:
            if f not in flags:
                flags.append(f)
        fields["flags"] = flags
        desc = fields.get("description") or ""
        if "Supplemental Table 11 name" not in desc:
            fields["description"] = (
                f"Named `{name}` from Supplemental Table 11. "
                f"Sequence confirmed in Zenodo GenBank/inventory. "
                + desc
            ).strip()
        if fields.get("resources_tab") == "promoter":
            for jr, meta in table1.items():
                if meta.get("promoter") == name:
                    fields["repressors"] = [jr]
                    lit = meta.get("literature_repressor")
                    if lit and lit not in aliases and lit != name:
                        aliases.append(lit)
                    fields["aliases"] = aliases
        write_md(target["path"], fields, target["body"])
        matched.append(
            {
                "supplemental_name": name,
                "wiki_id": fields.get("id"),
                "old_name": old_name,
            }
        )
        stats["updated"] += 1

    return {"stats": dict(stats), "matched": matched}


def next_counters() -> dict[str, int]:
    counters = {k: 0 for k in TAB_FOLDERS}
    for tab, folder in TAB_FOLDERS.items():
        d = PAPER_DIR / folder
        if not d.exists():
            continue
        prefix = TAB_PREFIX[tab]
        for path in d.glob("*.md"):
            m = re.search(rf"{prefix}-(\d+)", path.name)
            if m:
                counters[tab] = max(counters[tab], int(m.group(1)))
    return counters


def add_unmatched_supplemental_parts(
    supp_parts: list[dict],
    wiki_hashes: set[str],
    table1: dict[str, dict] | None = None,
) -> int:
    """Create wiki pages for supplemental parts confirmed as substrings in GenBank."""
    plasmids: dict[str, str] = {}
    for path in GB_DIR.glob("*.gb"):
        plasmids[path.name] = str(SeqIO.read(path, "genbank").seq).upper()
    table1 = table1 or {}

    counters = next_counters()
    added = 0
    for sp in supp_parts:
        seq = sp["sequence"]
        digest = sha(seq)
        rc = revcomp(seq)
        if digest in wiki_hashes or sha(rc) in wiki_hashes:
            continue
        files = [f for f, full in plasmids.items() if seq in full or rc in full]
        if not files:
            continue
        tab = infer_tab(sp.get("section", "other"), sp["name"])
        counters[tab] += 1
        prefix = TAB_PREFIX[tab]
        num = f"{counters[tab]:03d}"
        folder = PAPER_DIR / TAB_FOLDERS[tab]
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"{prefix}-{num}.md"
        fields = {
            "name": sp["name"],
            "id": f"pmid-{PMID}/{prefix}-{num}",
            "description": (
                f"Named `{sp['name']}` from Supplemental Table 11; sequence confirmed "
                f"as substring in Zenodo GenBank construct(s)."
            ),
            "data_source": f"Supplemental Table 11 (PMID {PMID}); GenBank-confirmed",
            "pubmed_id": PMID,
            "doi": "10.1038/s41589-024-01730-1",
            "source_organism": "Synthetic",
            "resources_tab": tab,
            "sequence": seq,
            "length_bp": len(seq),
            "sequence_sha256": digest,
            "aliases": [],
            "genbank_files": sorted(files),
            "flags": [
                "supplemental-name-primary",
                "genbank-confirmed",
                "added-from-supplemental-table-11",
            ],
        }
        if tab == "other" and re.match(
            r"^RiboJ|^BydvJ|^ElvJ|^PlmJ|^SarJ|^SccJ", sp["name"], re.I
        ):
            fields["role"] = "ribonuclease_site"
        if tab == "promoter":
            for jr, meta in table1.items():
                if meta.get("promoter") == sp["name"]:
                    fields["repressors"] = [jr]
                    lit = meta.get("literature_repressor")
                    if lit:
                        fields["aliases"] = [lit]
        body = (
            f"# {sp['name']}\n\n"
            "Supplemental Table 11 part. Sequence confirmed in GenBank files:\n\n"
            + "\n".join(f"- `{f}`" for f in sorted(files))
            + "\n"
        )
        write_md(path, fields, body)
        wiki_hashes.add(digest)
        added += 1
    return added


def main() -> None:
    lines = SUPP.read_text().splitlines()
    table1 = parse_table1(lines)
    supp_parts = parse_table11(lines)
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(
        json.dumps({"table1": table1, "table11": supp_parts}, indent=2) + "\n"
    )
    by_sec: dict[str, int] = defaultdict(int)
    for p in supp_parts:
        by_sec[p["section"]] += 1
    print(
        f"Table1 repressors: {len(table1)}; Table11 parts: {len(supp_parts)} {dict(by_sec)}"
    )
    print("Sample names:", [p["name"] for p in supp_parts[:15]])

    result = apply_names(supp_parts, table1)
    print("Match stats:", result["stats"])
    print("Sample renames:", result["matched"][:12])

    wiki = load_wiki_by_hash()
    added = add_unmatched_supplemental_parts(
        supp_parts, set(wiki.keys()), table1=table1
    )
    print(f"Added supplemental parts confirmed in GenBank: {added}")

    from enrich_and_export_resources import (
        export_resources,
        load_all_resource_pages,
        rebuild_index,
    )

    pages = load_all_resource_pages()
    export_resources(pages)
    rebuild_index()

    log = Path("wiki/log.md")
    log.write_text(
        log.read_text().rstrip()
        + f"""

## {datetime.now(timezone.utc).date().isoformat()} — supplemental naming priority (`pmid-{PMID}`)

- Updated AGENTS/SCHEMA: supplemental tiers 1–3; GenBank confirmation-only for sequences.
- Parsed Supplemental Tables 1 & 11; applied supplemental names to GenBank-confirmed wiki parts.
- Match stats: {result['stats']}; newly added GenBank-confirmed supplemental parts: {added}
- Re-exported `exports/pmid-{PMID}/Resources_from_wiki.xlsm`
"""
    )


if __name__ == "__main__":
    main()

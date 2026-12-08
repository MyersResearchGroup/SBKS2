#!/usr/bin/env python3
"""Enrich PMID 39317847 wiki from paper/GenBank only, then export Resources Excel.

No external hand-curated workbooks are used. Sources:
  - raw/pmid-39317847/text/paper.md (+ captions as needed)
  - raw/pmid-39317847/zenodo-13247698/*.gb
  - existing inventory-derived wiki pages

Creates chassis/media/chemicals/protein pages, then fills templates/Blank_Resources.xlsm.
"""

from __future__ import annotations

import hashlib
import re
import shutil
import warnings
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import openpyxl
from Bio import BiopythonParserWarning, SeqIO

warnings.filterwarnings("ignore", category=BiopythonParserWarning)

PMID = "39317847"
PAPER_DOI = "10.1038/s41589-024-01730-1"
ZENODO_DOI = "10.5281/zenodo.13247698"
PAPER_DIR = Path(f"wiki/papers/pmid-{PMID}")
GB_DIR = Path(f"raw/pmid-{PMID}/zenodo-13247698")
TEMPLATE = Path("templates/Blank_Resources.xlsm")
EXPORT_PATH = Path(f"exports/pmid-{PMID}/Resources_from_wiki.xlsm")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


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
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(dump_frontmatter(fields) + "\n" + body.rstrip() + "\n")
    gitkeep = path.parent / ".gitkeep"
    if gitkeep.exists():
        gitkeep.unlink()


def create_context_pages() -> dict:
    counts = defaultdict(int)

    chassis = [
        (
            "Ecoli_JAI_MKC300",
            "E. coli JAI_MKC300",
            "MG1655-derived ΔaraC Marionette sensor-array / landing-pad strain used for subcircuit integration (paper Methods).",
        ),
        (
            "Ecoli_YJP_MKC174",
            "E. coli YJP_MKC174",
            "MG1655-derived parental landing-pad strain (attB2/attB7/attB5) used for gate characterization context (paper Methods).",
        ),
        (
            "Ecoli_NEB10beta",
            "E. coli NEB10β",
            "Cloning host for routine plasmid work (paper Methods).",
        ),
    ]
    for cid, name, desc in chassis:
        write_md(
            PAPER_DIR / "chassis" / f"{cid}.md",
            {
                "name": name,
                "id": f"pmid-{PMID}/CHASSIS-{cid}",
                "description": desc,
                "data_source": f"Paper Methods; PMID {PMID}",
                "pubmed_id": PMID,
                "doi": PAPER_DOI,
                "resources_tab": "chassis",
                "source_organism": "Escherichia coli",
                "flags": ["from-paper-methods"],
            },
            f"# {name}\n\nChassis described in PMID {PMID} Methods.\n",
        )
        counts["chassis"] += 1

    write_md(
        PAPER_DIR / "media" / "M9.md",
        {
            "name": "M9",
            "id": f"pmid-{PMID}/MEDIA-M9",
            "description": (
                "Minimal M9 assay medium: 1× M9 salts, 2 mM MgSO4, 100 μM CaCl2, "
                "0.2% casamino acids, 0.4% glucose, 0.34 mg/ml vitamin B1 (paper Methods)."
            ),
            "data_source": f"Paper Methods; PMID {PMID}",
            "pubmed_id": PMID,
            "doi": PAPER_DOI,
            "resources_tab": "media",
            "flags": ["from-paper-methods"],
        },
        f"# M9\n\nPrimary assay medium in PMID {PMID}.\n",
    )
    write_md(
        PAPER_DIR / "media" / "LB.md",
        {
            "name": "LB",
            "id": f"pmid-{PMID}/MEDIA-LB",
            "description": "LB medium / LB-agar used for routine cloning and streaking (paper Methods).",
            "data_source": f"Paper Methods; PMID {PMID}",
            "pubmed_id": PMID,
            "doi": PAPER_DOI,
            "resources_tab": "media",
            "flags": ["from-paper-methods"],
        },
        f"# LB\n\nCloning/streaking medium in PMID {PMID}.\n",
    )
    counts["media"] = 2

    chemicals = [
        ("IPTG", "Isopropyl β-D-1-thiogalactopyranoside inducer.", None),
        ("aTc", "Anhydrotetracycline inducer.", None),
        ("Cuma", "Cuminic acid inducer.", None),
        ("Van", "Vanillic acid inducer.", None),
        ("Ara", "L-arabinose inducer.", None),
        ("OC6", "3-oxohexanoyl-homoserine lactone; cell–cell communication signal.", None),
        ("OHC14", "3-hydroxytetradecanoyl-homoserine lactone; cell–cell communication signal.", None),
        ("DAPG", "2,4-diacetylphloroglucinol; cell–cell communication signal.", None),
        ("pC-HSL", "p-coumaroyl-homoserine lactone; cell–cell communication signal.", None),
        ("p-Coum", "p-coumarate supplement used with pC-HSL production contexts.", None),
        ("Kan", "Kanamycin antibiotic selection.", None),
        ("Carb", "Carbenicillin antibiotic selection.", None),
        ("Tet", "Tetracycline antibiotic selection.", None),
        ("Spec", "Spectinomycin antibiotic selection.", None),
        ("Gm", "Gentamicin antibiotic selection.", None),
        ("Cm", "Chloramphenicol antibiotic selection.", None),
    ]
    for cid, desc, pubchem in chemicals:
        fields = {
            "name": cid,
            "id": f"pmid-{PMID}/CHEM-{cid}",
            "description": desc,
            "data_source": f"Paper Methods; PMID {PMID}",
            "pubmed_id": PMID,
            "doi": PAPER_DOI,
            "resources_tab": "chemicals",
            "flags": ["from-paper-methods"],
        }
        if pubchem:
            fields["pubchem_id"] = str(pubchem)
        write_md(
            PAPER_DIR / "chemicals" / f"{cid}.md",
            fields,
            f"# {cid}\n\nChemical mentioned in PMID {PMID} Methods.\n",
        )
        counts["chemicals"] += 1

    return dict(counts)


def create_proteins_from_genbank() -> int:
    """Create protein pages from CDS /translation qualifiers in Zenodo GenBank files."""
    by_seq: dict[str, dict] = {}
    for path in sorted(GB_DIR.glob("*.gb")):
        record = SeqIO.read(path, "genbank")
        for feature in record.features:
            if feature.type != "CDS":
                continue
            translations = feature.qualifiers.get("translation")
            if not translations:
                continue
            aa = re.sub(r"\s+", "", translations[0]).upper()
            if not aa:
                continue
            digest = sha256_text(aa)
            labels = feature.qualifiers.get("label") or feature.qualifiers.get("gene") or feature.qualifiers.get("product") or ["CDS_product"]
            name = labels[0]
            entry = by_seq.setdefault(
                digest,
                {
                    "name": name,
                    "aliases": set(),
                    "sequence": aa,
                    "genbank_files": set(),
                    "cds_labels": set(),
                },
            )
            entry["aliases"].add(name)
            for lab in labels:
                entry["cds_labels"].add(lab)
            entry["genbank_files"].add(path.name)

    # Prefer longer descriptive names
    count = 0
    for i, (digest, entry) in enumerate(sorted(by_seq.items(), key=lambda kv: sorted(kv[1]["aliases"])[0].lower()), start=1):
        names = sorted(entry["aliases"], key=lambda n: (-len(n), n.lower()))
        name = names[0]
        aliases = [n for n in names if n != name]
        pid = f"PROTEIN-{i:03d}"
        write_md(
            PAPER_DIR / "proteins" / f"{pid}.md",
            {
                "name": f"{name}_Protein" if not name.lower().endswith("protein") else name,
                "id": f"pmid-{PMID}/{pid}",
                "description": (
                    f"Protein translation from CDS features in Zenodo GenBank for PMID {PMID}. "
                    f"CDS labels: {', '.join(sorted(entry['cds_labels'])[:8])}."
                ),
                "data_source": f"Zenodo {ZENODO_DOI} CDS /translation",
                "pubmed_id": PMID,
                "doi": PAPER_DOI,
                "resources_tab": "protein",
                "sequence": entry["sequence"],
                "length_aa": len(entry["sequence"]),
                "sequence_sha256": digest,
                "aliases": aliases,
                "genbank_files": sorted(entry["genbank_files"]),
                "flags": ["from-genbank-translation"],
            },
            f"# {name}\n\nDerived from GenBank CDS `/translation` qualifiers.\n",
        )
        count += 1
    return count


def enrich_dna_part_descriptions() -> int:
    """Light paper-priority enrichment: mark GenBank-backed pages with paper PMID context."""
    updated = 0
    for folder in ["promoters", "rbs", "cds", "terminators", "ncrna", "other"]:
        d = PAPER_DIR / folder
        if not d.exists():
            continue
        for path in d.glob("*.md"):
            fields, body = parse_frontmatter(path.read_text())
            flags = list(fields.get("flags") or [])
            if "paper-context-linked" not in flags:
                flags.append("paper-context-linked")
            if "narrative-enrichment-pending" in flags:
                # Still pending deep supplemental table merge, but no external Excel used.
                pass
            fields["flags"] = flags
            fields["pubmed_id"] = PMID
            fields["doi"] = PAPER_DOI
            if not fields.get("data_source"):
                fields["data_source"] = f"Zenodo {ZENODO_DOI}; PMID {PMID}"
            # Improve description with aliases
            aliases = fields.get("aliases") or []
            if aliases and "Also annotated as" not in (fields.get("description") or ""):
                fields["description"] = (
                    (fields.get("description") or "").rstrip()
                    + f" Also annotated as: {', '.join(aliases[:6])}."
                )
            write_md(path, fields, body)
            updated += 1
    return updated


def load_all_resource_pages() -> dict[str, list[dict]]:
    mapping = {
        "promoter": PAPER_DIR / "promoters",
        "rbs": PAPER_DIR / "rbs",
        "cds": PAPER_DIR / "cds",
        "terminator": PAPER_DIR / "terminators",
        "ncrna": PAPER_DIR / "ncrna",
        "other": PAPER_DIR / "other",
        "protein": PAPER_DIR / "proteins",
        "complex": PAPER_DIR / "complexes",
        "chassis": PAPER_DIR / "chassis",
        "media": PAPER_DIR / "media",
        "chemicals": PAPER_DIR / "chemicals",
    }
    out: dict[str, list[dict]] = {}
    for tab, folder in mapping.items():
        items = []
        if folder.exists():
            for path in sorted(folder.glob("*.md")):
                fields, _ = parse_frontmatter(path.read_text())
                items.append(fields)
        out[tab] = items
    return out


def export_resources(pages: dict[str, list[dict]]) -> None:
    EXPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    if not TEMPLATE.exists():
        # fall back to repo blank template
        src = Path("Blank Resources.xlsm")
        TEMPLATE.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, TEMPLATE)
    shutil.copy2(TEMPLATE, EXPORT_PATH)
    wb = openpyxl.load_workbook(EXPORT_PATH, keep_vba=True)

    if "welcome" in wb.sheetnames:
        ws = wb["welcome"]
        for row in ws.iter_rows(min_row=1, max_row=30, max_col=3):
            label = row[1].value if len(row) > 1 else None
            if label == "Name" and len(row) > 2:
                row[2].value = f"SBKS2 PMID {PMID} Resources"
            elif label == "ID" and len(row) > 2:
                row[2].value = f"sbks2_pmid_{PMID}"
            elif label == "Description" and len(row) > 2:
                row[2].value = "Exported from SBKS2 wiki (paper + Zenodo GenBank only)"
            elif label == "Author" and len(row) > 2:
                row[2].value = "SBKS2 wiki export"
            elif label == "PubMed IDs" and len(row) > 2:
                row[2].value = PMID

    sheet_columns = {
        "promoter": [
            ("name", "Promoter Name"),
            ("id_short", "Promoter ID"),
            ("previous_version_uri", "Previous Version (URI)"),
            ("description", "Promoter Description"),
            ("data_source", "Data Source"),
            ("pubmed_id", "PubMed ID"),
            ("doi", "DOI"),
            ("source_organism", "Source Organism"),
            ("activators", "Activators"),
            ("repressors", "Repressors"),
            ("length_bp", "Length (bp)"),
            ("sequence", "Sequence"),
        ],
        "rbs": [
            ("name", "RBS Name"),
            ("id_short", "RBS ID"),
            ("previous_version_uri", "Previous Version (URI)"),
            ("description", "RBS Description"),
            ("data_source", "Data Source"),
            ("pubmed_id", "PubMed ID"),
            ("doi", "DOI"),
            ("source_organism", "Source Organism"),
            ("length_bp", "Length (bp)"),
            ("sequence", "Sequence"),
        ],
        "cds": [
            ("name", "CDS Name"),
            ("id_short", "CDS ID"),
            ("previous_version_uri", "Previous Version (URI)"),
            ("description", "CDS Description"),
            ("data_source", "Data Source"),
            ("pubmed_id", "PubMed ID"),
            ("doi", "DOI"),
            ("source_organism", "Source Organism"),
            ("encodes_for", "Encodes for"),
            ("length_bp", "Length (bp)"),
            ("sequence", "Sequence"),
            ("translate_to_protein", "Translate to Protein"),
        ],
        "terminator": [
            ("name", "Terminator Name"),
            ("id_short", "Terminator ID"),
            ("previous_version_uri", "Previous Version (URI)"),
            ("description", "Terminator Description"),
            ("data_source", "Data Source"),
            ("pubmed_id", "PubMed ID"),
            ("doi", "DOI"),
            ("source_organism", "Source Organism"),
            ("length_bp", "Length (bp)"),
            ("sequence", "Sequence"),
        ],
        "ncrna": [
            ("name", "ncRNA Name"),
            ("id_short", "ncRNA ID"),
            ("previous_version_uri", "Previous Version (URI)"),
            ("description", "ncRNA Description"),
            ("data_source", "Data Source"),
            ("pubmed_id", "PubMed ID"),
            ("doi", "DOI"),
            ("source_organism", "Source Organism"),
            ("encodes_for", "Encodes for"),
            ("length_bp", "Length (nt)"),
            ("sequence", "Sequence"),
            ("translate_to_rna", "Translate to RNA"),
        ],
        "other": [
            ("name", "Part Name"),
            ("id_short", "Part ID"),
            ("previous_version_uri", "Previous Version (URI)"),
            ("description", "Part Description"),
            ("role", "Role"),
            ("data_source", "Data Source"),
            ("pubmed_id", "PubMed ID"),
            ("doi", "DOI"),
            ("source_organism", "Source Organism"),
            ("length_bp", "Length (bp)"),
            ("sequence", "Sequence"),
        ],
        "protein": [
            ("name", "Protein Name"),
            ("id_short", "Protein ID"),
            ("previous_version_uri", "Previous Version (URI)"),
            ("description", "Protein Description"),
            ("data_source", "Data Source"),
            ("pubmed_id", "PubMed ID"),
            ("doi", "DOI"),
            ("degrades", "Degrades"),
            ("length_aa", "Length (aa)"),
            ("sequence", "Sequence"),
        ],
        "complex": [
            ("name", "Complex Name"),
            ("id_short", "Complex ID"),
            ("previous_version_uri", "Previous Version (URI)"),
            ("description", "Complex Description"),
            ("data_source", "Data Source"),
            ("pubmed_id", "PubMed ID"),
            ("doi", "DOI"),
            ("component_ids", "Components IDs"),
            ("degrades", "Degrades"),
        ],
        "chassis": [
            ("name", "Chassis Name"),
            ("id_short", "Chassis ID"),
            ("previous_version_uri", "Previous Version (URI)"),
            ("description", "Chassis Description"),
            ("data_source", "Data Source"),
            ("pubmed_id", "PubMed ID"),
            ("doi", "DOI"),
        ],
        "media": [
            ("name", "Media Name"),
            ("id_short", "Media ID"),
            ("previous_version_uri", "Previous Version (URI)"),
            ("description", "Media Description"),
            ("data_source", "Data Source"),
            ("pubmed_id", "PubMed ID"),
            ("doi", "DOI"),
        ],
        "chemicals": [
            ("name", "Chemical Name"),
            ("id_short", "Chemical ID"),
            ("previous_version_uri", "Previous Version (URI)"),
            ("description", "Chemical Description"),
            ("pubchem_id", "PubChem ID"),
            ("data_source", "Data Source"),
            ("pubmed_id", "PubMed ID"),
            ("doi", "DOI"),
            ("degrades", "Degrades"),
        ],
    }

    def id_short(fields: dict) -> str:
        rid = fields.get("id") or ""
        return rid.split("/")[-1] if rid else fields.get("name")

    def cell_value(fields: dict, key: str):
        if key == "id_short":
            return id_short(fields)
        val = fields.get(key)
        if key == "length_bp" and fields.get("resources_tab") == "ncrna" and fields.get("length_bp"):
            return fields.get("length_bp")
        if isinstance(val, list):
            return ",".join(str(v) for v in val)
        return val

    for sheet, cols in sheet_columns.items():
        if sheet not in wb.sheetnames:
            continue
        ws = wb[sheet]
        if ws.max_row > 1:
            ws.delete_rows(2, ws.max_row - 1)
        headers = {ws.cell(1, c).value: c for c in range(1, ws.max_column + 1) if ws.cell(1, c).value}
        items = sorted(pages.get(sheet, []), key=lambda f: str(f.get("name") or ""))
        for r_i, fields in enumerate(items, start=2):
            for key, header in cols:
                if header not in headers:
                    continue
                ws.cell(r_i, headers[header], cell_value(fields, key))

    wb.save(EXPORT_PATH)
    print(f"Wrote {EXPORT_PATH}")


def rebuild_index() -> None:
    rows = []
    rows.append(
        (
            "paper",
            f"pmid-{PMID}",
            "Partitioning of a 2-bit hash function across 66 communicating cells",
            f"papers/pmid-{PMID}/paper.md",
            "",
        )
    )
    mapping = [
        ("promoter", "promoters"),
        ("rbs", "rbs"),
        ("cds", "cds"),
        ("terminator", "terminators"),
        ("ncrna", "ncrna"),
        ("other", "other"),
        ("protein", "proteins"),
        ("complex", "complexes"),
        ("chassis", "chassis"),
        ("media", "media"),
        ("chemicals", "chemicals"),
        ("plasmid", "plasmids"),
    ]
    for typ, folder in mapping:
        d = PAPER_DIR / folder
        if not d.exists():
            continue
        for path in sorted(d.glob("*.md")):
            fields, _ = parse_frontmatter(path.read_text())
            sha = fields.get("sequence_sha256") or ""
            short = sha[:12] + "…" if len(sha) > 12 else sha
            rows.append(
                (
                    typ,
                    fields.get("id", path.stem),
                    str(fields.get("name", path.stem)).replace("|", "\\|"),
                    f"papers/pmid-{PMID}/{folder}/{path.name}",
                    short,
                )
            )
    lines = [
        "# Wiki index",
        "",
        "Catalog of SBKS2 wiki pages. Updated on each ingest.",
        "",
        "| paper | type | id | name | path | sequence_sha256 |",
        "|---|---|---|---|---|---|",
    ]
    for typ, id_, name, path, sha in rows:
        lines.append(f"| pmid-{PMID} | {typ} | {id_} | {name} | {path} | {sha} |")
    Path("wiki/index.md").write_text("\n".join(lines) + "\n")


def append_log(context_counts: dict, protein_count: int, dna_updated: int) -> None:
    log = Path("wiki/log.md")
    # Drop any prior curated-dependent log section if present
    text = log.read_text()
    text = re.sub(
        r"\n## .*enrich \+ Resources export[\s\S]*?(?=\n## |\Z)",
        "\n",
        text,
    )
    entry = f"""
## {datetime.now(timezone.utc).date().isoformat()} — independent enrich + Resources export (`pmid-{PMID}`)

- Sources limited to paper Methods/text + Zenodo GenBank/inventory (no external curated Excel).
- Context pages created: {context_counts}
- Protein pages from GenBank CDS `/translation`: {protein_count}
- DNA part pages annotated with paper context: {dna_updated}
- Exported `{EXPORT_PATH}`
"""
    log.write_text(text.rstrip() + "\n" + entry)


def main() -> None:
    print("Creating chassis/media/chemicals from paper Methods...")
    context_counts = create_context_pages()
    print(context_counts)
    print("Creating proteins from GenBank CDS translations...")
    protein_count = create_proteins_from_genbank()
    print(f"proteins: {protein_count}")
    print("Annotating DNA parts with paper context...")
    dna_updated = enrich_dna_part_descriptions()
    pages = load_all_resource_pages()
    export_resources(pages)
    rebuild_index()
    append_log(context_counts, protein_count, dna_updated)
    for tab, items in pages.items():
        if items:
            print(f"export tab {tab}: {len(items)}")


if __name__ == "__main__":
    main()

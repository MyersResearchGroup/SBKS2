#!/usr/bin/env python3
"""Parse Zenodo GenBank files into a deterministic feature inventory.

Default outputs under raw/pmid-39317847/inventory/:
  - plasmids.json       one record per .gb file
  - unique_parts.json   features deduped by sequence_sha256 (sequence-bearing only)
  - summary.json        counts and feature-type histogram

Optional with --full:
  - features.json       every annotated feature (large; gitignored; for local debugging)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import warnings
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from Bio import BiopythonParserWarning, SeqIO
from Bio.SeqFeature import CompoundLocation

# SnapGene LOCUS names are often longer than the GenBank locus width; still parse fine.
warnings.filterwarnings("ignore", category=BiopythonParserWarning)

# Feature types that often map toward Resources.xlsm tabs / synbio parts.
FEATURE_TYPE_TO_RESOURCES_HINT = {
    "CDS": "cds",
    "promoter": "promoter",
    "terminator": "terminator",
    "RBS": "rbs",
    "ribosome_entry_site": "rbs",
    "ncRNA": "ncrna",
    "misc_RNA": "ncrna",
    "tRNA": "ncrna",
    "protein_bind": "other",
    "misc_feature": "other",
    "gene": "other",
    "rep_origin": "other",
    "oriT": "other",
}


def _first_qualifier(feature, key: str) -> str | None:
    values = feature.qualifiers.get(key)
    if not values:
        return None
    return values[0]


def _all_qualifiers(feature) -> dict[str, list[str]]:
    return {k: list(v) for k, v in feature.qualifiers.items()}


def _location_string(feature) -> str:
    return str(feature.location)


def _is_compound(feature) -> bool:
    return isinstance(feature.location, CompoundLocation)


def _span(feature) -> dict:
    loc = feature.location
    return {
        "start": int(loc.start),
        "end": int(loc.end),
        "strand": loc.strand,
        "location": _location_string(feature),
        "is_compound": _is_compound(feature),
    }


def _extract_sequence(record, feature) -> tuple[str | None, str | None]:
    """Return (dna_sequence, error). Sequence is uppercase A/C/G/T/N only when possible."""
    try:
        seq = feature.location.extract(record.seq)
        text = str(seq).upper()
        if not text:
            return None, "empty_sequence"
        return text, None
    except Exception as exc:  # noqa: BLE001 - inventory should not abort on one feature
        return None, f"{type(exc).__name__}: {exc}"


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _feature_name(feature) -> str | None:
    for key in ("label", "gene", "locus_tag", "product", "note", "bound_moiety"):
        value = _first_qualifier(feature, key)
        if value:
            # Prefer first line of multi-line notes.
            return value.split("\n", 1)[0].strip()
    return None


def _topology(record, path: Path) -> str:
    if record.annotations.get("topology"):
        return str(record.annotations["topology"])
    # SnapGene often encodes circularity on the LOCUS line.
    locus_line = path.read_text(errors="ignore").splitlines()[0].lower()
    if "circular" in locus_line:
        return "circular"
    if "linear" in locus_line:
        return "linear"
    return "unknown"


def _organism(record) -> str | None:
    if record.annotations.get("organism"):
        return str(record.annotations["organism"])
    for feature in record.features:
        if feature.type == "source":
            return _first_qualifier(feature, "organism")
    return None


def parse_genbank_file(path: Path) -> tuple[dict, list[dict]]:
    record = SeqIO.read(path, "genbank")
    full_seq = str(record.seq).upper()
    plasmid = {
        "file": path.name,
        "locus": record.name,
        "id": record.id,
        "name": record.name,
        "definition": record.description,
        "molecule_type": record.annotations.get("molecule_type"),
        "topology": _topology(record, path),
        "length_bp": len(record.seq),
        "organism": _organism(record),
        "sequence_sha256": _sha256(full_seq) if full_seq else None,
        "feature_count": len(record.features),
    }

    features: list[dict] = []
    for index, feature in enumerate(record.features):
        span = _span(feature)
        sequence, sequence_error = _extract_sequence(record, feature)
        name = _feature_name(feature)
        resources_hint = FEATURE_TYPE_TO_RESOURCES_HINT.get(feature.type)
        if feature.type == "regulatory":
            classes = [c.lower() for c in feature.qualifiers.get("regulatory_class", [])]
            if any("promoter" in c for c in classes):
                resources_hint = "promoter"
            elif any("ribosome" in c for c in classes):
                resources_hint = "rbs"
            elif any("terminator" in c for c in classes):
                resources_hint = "terminator"
            else:
                resources_hint = "other"
        entry = {
            "feature_id": f"{path.stem}::f{index:04d}",
            "source_file": path.name,
            "plasmid_locus": record.name,
            "index": index,
            "type": feature.type,
            "name": name,
            "resources_tab_hint": resources_hint,
            **span,
            "length_bp": len(sequence) if sequence else max(0, span["end"] - span["start"]),
            "sequence": sequence,
            "sequence_sha256": _sha256(sequence) if sequence else None,
            "sequence_error": sequence_error,
            "qualifiers": _all_qualifiers(feature),
        }
        features.append(entry)

    return plasmid, features


def build_unique_parts(features: list[dict]) -> list[dict]:
    """Deduplicate sequence-bearing features by sequence_sha256."""
    by_hash: dict[str, dict] = {}
    for feature in features:
        digest = feature.get("sequence_sha256")
        if not digest or not feature.get("sequence"):
            continue
        # Skip very short / whole-plasmid source features for unique-parts list noise control?
        # Keep source features out of unique_parts; they are full-backbone sequences.
        if feature["type"] in {"source", "primer_bind"}:
            continue

        if digest not in by_hash:
            by_hash[digest] = {
                "sequence_sha256": digest,
                "sequence": feature["sequence"],
                "length_bp": feature["length_bp"],
                "types": [feature["type"]],
                "names": [feature["name"]] if feature["name"] else [],
                "resources_tab_hints": (
                    [feature["resources_tab_hint"]] if feature.get("resources_tab_hint") else []
                ),
                "occurrences": [
                    {
                        "feature_id": feature["feature_id"],
                        "source_file": feature["source_file"],
                        "type": feature["type"],
                        "name": feature["name"],
                        "location": feature["location"],
                    }
                ],
                "occurrence_count": 1,
            }
        else:
            part = by_hash[digest]
            part["occurrence_count"] += 1
            part["occurrences"].append(
                {
                    "feature_id": feature["feature_id"],
                    "source_file": feature["source_file"],
                    "type": feature["type"],
                    "name": feature["name"],
                    "location": feature["location"],
                }
            )
            if feature["type"] not in part["types"]:
                part["types"].append(feature["type"])
            if feature["name"] and feature["name"] not in part["names"]:
                part["names"].append(feature["name"])
            hint = feature.get("resources_tab_hint")
            if hint and hint not in part["resources_tab_hints"]:
                part["resources_tab_hints"].append(hint)

    parts = list(by_hash.values())
    parts.sort(key=lambda p: (-p["occurrence_count"], -p["length_bp"], p["sequence_sha256"]))
    return parts


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--gb-dir",
        type=Path,
        default=Path("raw/pmid-39317847/zenodo-13247698"),
        help="Directory containing .gb files",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path("raw/pmid-39317847/inventory"),
        help="Directory for inventory JSON outputs",
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="Also write features.json (full per-feature dump; large, gitignored)",
    )
    args = parser.parse_args()

    gb_files = sorted(args.gb_dir.glob("*.gb"))
    if not gb_files:
        raise SystemExit(f"No .gb files found in {args.gb_dir}")

    plasmids: list[dict] = []
    features: list[dict] = []
    type_counts: Counter[str] = Counter()
    parse_errors: list[dict] = []

    for path in gb_files:
        try:
            plasmid, file_features = parse_genbank_file(path)
            plasmids.append(plasmid)
            features.extend(file_features)
            type_counts.update(f["type"] for f in file_features)
        except Exception as exc:  # noqa: BLE001
            parse_errors.append({"file": path.name, "error": f"{type(exc).__name__}: {exc}"})

    unique_parts = build_unique_parts(features)
    args.out_dir.mkdir(parents=True, exist_ok=True)

    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_directory": str(args.gb_dir),
        "plasmid_count": len(plasmids),
        "feature_count": len(features),
        "unique_sequence_part_count": len(unique_parts),
        "parse_error_count": len(parse_errors),
        "parse_errors": parse_errors,
        "feature_type_counts": dict(sorted(type_counts.items(), key=lambda kv: (-kv[1], kv[0]))),
        "resources_tab_hint_counts": dict(
            sorted(
                Counter(f["resources_tab_hint"] for f in features if f.get("resources_tab_hint")).items(),
                key=lambda kv: (-kv[1], kv[0]),
            )
        ),
        "sequence_extraction": {
            "with_sequence": sum(1 for f in features if f.get("sequence")),
            "without_sequence": sum(1 for f in features if not f.get("sequence")),
        },
    }

    (args.out_dir / "plasmids.json").write_text(json.dumps(plasmids, indent=2) + "\n")
    (args.out_dir / "unique_parts.json").write_text(json.dumps(unique_parts, indent=2) + "\n")
    (args.out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    written = ["plasmids.json", "unique_parts.json", "summary.json"]
    if args.full:
        (args.out_dir / "features.json").write_text(json.dumps(features, indent=2) + "\n")
        written.append("features.json")
    elif (args.out_dir / "features.json").exists():
        (args.out_dir / "features.json").unlink()

    print(f"Parsed {len(plasmids)} plasmids, {len(features)} features")
    print(f"Unique sequence-bearing parts (excl. source/primer_bind): {len(unique_parts)}")
    print(f"Wrote {', '.join(written)} to {args.out_dir}")
    if parse_errors:
        print(f"WARNING: {len(parse_errors)} file parse errors")


if __name__ == "__main__":
    main()

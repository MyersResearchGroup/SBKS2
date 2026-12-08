#!/usr/bin/env python3
"""Extract text (and figure/table captions) from pilot paper PDFs.

Default outputs under raw/pmid-39317847/text/:
  - paper.md
  - supplemental.md
  - figure_captions.md
  - table_captions.md
  - summary.json
"""

from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path

import pdfplumber

CAPTION_START = re.compile(
    r"^(?:Extended Data )?(?:Fig(?:ure)?|Table|Supplementary Fig(?:ure)?|Supplementary Table|"
    r"Extended Data Fig(?:ure)?|Extended Data Table)\s*[\.\:]?\s*[S]?\d+",
    re.IGNORECASE,
)
FIGURE_CAPTION = re.compile(
    r"^(?:Extended Data )?(?:Fig(?:ure)?|Supplementary Fig(?:ure)?|Extended Data Fig(?:ure)?)\s*",
    re.IGNORECASE,
)
TABLE_CAPTION = re.compile(
    r"^(?:Extended Data )?(?:Table|Supplementary Table|Extended Data Table)\s*",
    re.IGNORECASE,
)


def _normalize_whitespace(text: str) -> str:
    text = text.replace("\x00", "")
    # Keep paragraph breaks; collapse runaway spaces within lines.
    lines = [re.sub(r"[ \t]+", " ", line).rstrip() for line in text.splitlines()]
    return "\n".join(lines).strip() + "\n"


def extract_pdf(path: Path) -> tuple[str, list[dict], dict]:
    pages_md: list[str] = []
    page_stats: list[dict] = []
    with pdfplumber.open(path) as pdf:
        for i, page in enumerate(pdf.pages, start=1):
            raw = page.extract_text() or ""
            cleaned = _normalize_whitespace(raw)
            pages_md.append(f"## Page {i}\n\n{cleaned if cleaned.strip() else '_No extractable text on this page._\n'}")
            page_stats.append(
                {
                    "page": i,
                    "chars": len(cleaned),
                    "has_text": bool(cleaned.strip()),
                    "width": float(page.width),
                    "height": float(page.height),
                }
            )
    body = f"# {path.name}\n\n" + "\n".join(pages_md)
    stats = {
        "source_file": path.name,
        "page_count": len(page_stats),
        "pages_with_text": sum(1 for p in page_stats if p["has_text"]),
        "pages_without_text": sum(1 for p in page_stats if not p["has_text"]),
        "total_chars": sum(p["chars"] for p in page_stats),
        "pages": page_stats,
    }
    return body, page_stats, stats


def _is_caption_start(line: str) -> bool:
    return bool(CAPTION_START.match(line.strip()))


def collect_captions(markdown_body: str, source_label: str) -> tuple[list[dict], list[dict]]:
    """Heuristic caption harvest from page-extracted text."""
    figures: list[dict] = []
    tables: list[dict] = []
    current_page = None
    current: dict | None = None
    bucket: list[dict] | None = None

    def flush() -> None:
        nonlocal current, bucket
        if current and bucket is not None:
            current["text"] = current["text"].strip()
            bucket.append(current)
        current = None
        bucket = None

    for line in markdown_body.splitlines():
        if line.startswith("## Page "):
            flush()
            try:
                current_page = int(line.removeprefix("## Page ").strip())
            except ValueError:
                current_page = None
            continue

        stripped = line.strip()
        if not stripped:
            if current is not None:
                current["text"] += "\n"
            continue

        if _is_caption_start(stripped):
            flush()
            if FIGURE_CAPTION.match(stripped) and not TABLE_CAPTION.match(stripped):
                bucket = figures
                kind = "figure"
            else:
                bucket = tables
                kind = "table"
            current = {
                "kind": kind,
                "source": source_label,
                "page": current_page,
                "text": stripped + "\n",
            }
            continue

        if current is not None:
            # Stop caption block on clear section headers / new numbered headings.
            if re.match(r"^(Abstract|Introduction|Results|Discussion|Methods|References|Acknowledgements)\b", stripped):
                flush()
                continue
            if len(current["text"]) > 4000:
                flush()
                continue
            current["text"] += stripped + "\n"

    flush()
    return figures, tables


def captions_to_markdown(title: str, items: list[dict]) -> str:
    lines = [f"# {title}", ""]
    if not items:
        lines.append("_No captions detected by heuristic extractor._")
        lines.append("")
        return "\n".join(lines)
    for i, item in enumerate(items, start=1):
        loc = f"{item['source']} p.{item['page']}" if item.get("page") else item["source"]
        lines.append(f"## {i}. ({loc})")
        lines.append("")
        lines.append(item["text"].strip())
        lines.append("")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--paper",
        type=Path,
        default=Path("raw/pmid-39317847/paper.pdf"),
    )
    parser.add_argument(
        "--supplemental",
        type=Path,
        default=Path("raw/pmid-39317847/supplemental.pdf"),
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path("raw/pmid-39317847/text"),
    )
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    paper_md, _, paper_stats = extract_pdf(args.paper)
    supp_md, _, supp_stats = extract_pdf(args.supplemental)

    fig_caps: list[dict] = []
    table_caps: list[dict] = []
    for label, body in (("paper", paper_md), ("supplemental", supp_md)):
        figs, tables = collect_captions(body, label)
        fig_caps.extend(figs)
        table_caps.extend(tables)

    (args.out_dir / "paper.md").write_text(paper_md)
    (args.out_dir / "supplemental.md").write_text(supp_md)
    (args.out_dir / "figure_captions.md").write_text(
        captions_to_markdown("Figure captions (heuristic)", fig_caps)
    )
    (args.out_dir / "table_captions.md").write_text(
        captions_to_markdown("Table captions (heuristic)", table_caps)
    )

    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "generator": "scripts/extract_pdf_text.py",
        "note": (
            "Text/caption extraction only. Figure pixel content is not OCR'd; "
            "use GenBank inventory for sequences and flag figure-only facts during ingest."
        ),
        "paper": paper_stats,
        "supplemental": supp_stats,
        "caption_counts": {
            "figures": len(fig_caps),
            "tables": len(table_caps),
        },
        "outputs": [
            "paper.md",
            "supplemental.md",
            "figure_captions.md",
            "table_captions.md",
            "summary.json",
        ],
    }
    (args.out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")

    print(
        f"Extracted paper: {paper_stats['page_count']} pages, "
        f"{paper_stats['total_chars']} chars "
        f"({paper_stats['pages_without_text']} empty)"
    )
    print(
        f"Extracted supplemental: {supp_stats['page_count']} pages, "
        f"{supp_stats['total_chars']} chars "
        f"({supp_stats['pages_without_text']} empty)"
    )
    print(f"Captions: {len(fig_caps)} figures, {len(table_caps)} tables")
    print(f"Wrote text extracts to {args.out_dir}")


if __name__ == "__main__":
    main()

# PMID 39317847 Resources export

- `Resources_from_wiki.xlsm` — filled from the SBKS2 wiki using only:
  - paper/supplemental text extracts
  - Zenodo GenBank + inventory-derived wiki pages

No external hand-curated Excel is used for generation.

```bash
.venv/bin/python scripts/ingest_inventory_to_wiki.py
.venv/bin/python scripts/enrich_and_export_resources.py
```

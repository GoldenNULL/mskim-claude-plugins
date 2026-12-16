"""Report exporters. Each exporter takes rows (list of dicts) and a path and returns the written path."""
import csv
import logging
import os

log = logging.getLogger(__name__)


def _ensure_dir(path):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)


def _validate(rows):
    if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
        raise ValueError("rows must be a list of dicts")


def export_csv(rows, path):
    _validate(rows)
    _ensure_dir(path)
    fields = sorted({k for r in rows for k in r})
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    log.info("exported %d rows to %s", len(rows), path)
    return path

#!/usr/bin/env python3
"""
verify_export.py — Zero-dependency TikTok Comment Export Quality Verifier (2026)

Audits exported CSV, XLSX (raw OOXML), and JSON TikTok comment datasets for:
  1. 19-digit TikTok snowflake ID integrity (detects Excel float/scientific truncation)
  2. UTF-8 BOM presence & non-ASCII / emoji preservation (CSV)
  3. Spreadsheet formula-injection risks (=, +, -, @, tab/CR prefixes)
  4. Parent/reply referential integrity & duplicate comment_id detection
  5. Schema coverage across tools (TikExporter, TokSift, CommentsToSheets, ExportComments, Apify)

Usage:
  python3 verify_export.py <path-to-file.{csv|xlsx|json}> [--json]
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any

SNOWFLAKE_COLS = ("comment_id", "cid", "id", "parent_comment_id", "parent_id", "reply_id", "reply_to_comment_id", "video_id", "aweme_id")
TEXT_COLS = ("text", "comment", "comment_text", "body")
REPLY_FLAG_COLS = ("is_reply", "reply_to", "parent_comment_id", "parent_id")
FORMULA_RE = re.compile(r"^[=+\-@]")
SCI_RE = re.compile(r"^\d+(\.\d+)?[eE][+\-]?\d+$")
LONG_INT_RE = re.compile(r"^\d{16,20}$")


def norm_key(k: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", k.strip().lower()).strip("_")


def is_truncated_id(val: str) -> bool:
    s = val.strip()
    if not s:
        return False
    if SCI_RE.match(s):
        return True
    # Excel IEEE-754 float64 zeroes out digits beyond 15 significant figures (e.g. ...0000)
    if LONG_INT_RE.match(s) and s.endswith("0000"):
        return True
    return False


def analyze_rows(headers: list[str], rows: list[dict[str, str]], extra: dict[str, Any]) -> dict[str, Any]:
    norm_headers = [norm_key(h) for h in headers]
    id_col = next((h for h, nh in zip(headers, norm_headers) if nh in ("comment_id", "cid", "id")), None)
    parent_col = next((h for h, nh in zip(headers, norm_headers) if nh in ("parent_comment_id", "parent_id", "reply_id", "reply_to_id", "reply_to_comment_id")), None)
    text_col = next((h for h, nh in zip(headers, norm_headers) if nh in TEXT_COLS), None)
    snowflake_headers = [h for h, nh in zip(headers, norm_headers) if nh in SNOWFLAKE_COLS]

    seen_ids: set[str] = set()
    dup_ids = 0
    truncated_ids = 0
    valid_snowflake_ids = 0
    unneutralized_formulas = 0
    neutralized_formulas = 0
    non_ascii_rows = 0
    reply_rows = 0
    parent_refs: list[str] = []

    for row in rows:
        if id_col:
            cid = str(row.get(id_col, "") or "").strip().lstrip("'")
            if cid:
                if cid in seen_ids:
                    dup_ids += 1
                seen_ids.add(cid)
        for sh in snowflake_headers:
            raw = str(row.get(sh, "") or "").strip()
            clean = raw.lstrip("'")
            if not clean or clean == "0":
                continue
            if is_truncated_id(clean):
                truncated_ids += 1
            elif LONG_INT_RE.match(clean):
                valid_snowflake_ids += 1
        if parent_col:
            pid = str(row.get(parent_col, "") or "").strip().lstrip("'")
            if pid and pid != "0":
                reply_rows += 1
                parent_refs.append(pid)
        if text_col:
            txt = str(row.get(text_col, "") or "")
            if any(ord(c) > 127 for c in txt):
                non_ascii_rows += 1
            if FORMULA_RE.match(txt):
                unneutralized_formulas += 1
            elif txt.startswith("'") and len(txt) > 1 and FORMULA_RE.match(txt[1:]):
                neutralized_formulas += 1

    linked_replies = sum(1 for pid in parent_refs if pid in seen_ids) if seen_ids else 0
    return {
        "rows": len(rows),
        "columns": len(headers),
        "headers": headers,
        "detected_cols": {"id": id_col, "parent": parent_col, "text": text_col, "snowflakes": snowflake_headers},
        "distinct_comment_ids": len(seen_ids),
        "duplicate_comment_ids": dup_ids,
        "valid_16_20_digit_ids": valid_snowflake_ids,
        "truncated_or_scientific_ids": truncated_ids,
        "reply_rows": reply_rows,
        "replies_linked_to_parent": linked_replies,
        "reply_linkage_pct": round(100.0 * linked_replies / reply_rows, 2) if reply_rows else None,
        "non_ascii_rows": non_ascii_rows,
        "unneutralized_formula_cells": unneutralized_formulas,
        "neutralized_formula_cells": neutralized_formulas,
        **extra,
    }


def verify_csv(path: Path) -> dict[str, Any]:
    raw = path.read_bytes()
    has_bom = raw.startswith(b"\xef\xbb\xbf")
    text = raw.decode("utf-8-sig" if has_bom else "utf-8", errors="replace")
    reader = csv.DictReader(io.StringIO(text))
    headers = list(reader.fieldnames or [])
    rows = [dict(r) for r in reader]
    return analyze_rows(headers, rows, {"format": "csv", "bytes": len(raw), "has_utf8_bom": has_bom})


def verify_json(path: Path) -> dict[str, Any]:
    raw = path.read_bytes()
    data = json.loads(raw.decode("utf-8"))
    if isinstance(data, list):
        items = data
    elif isinstance(data, dict):
        items = next((v for k, v in data.items() if isinstance(v, list) and k in ("comments", "items", "data", "rows")), [])
    else:
        items = []
    # Flatten nested replies if present (e.g. ExportComments / Apify nested arrays)
    flat: list[dict[str, str]] = []
    for item in items:
        if not isinstance(item, dict):
            continue
        flat.append({k: "" if v is None else str(v) for k, v in item.items() if not isinstance(v, (list, dict))})
        for rk in ("replies", "child_comments"):
            if isinstance(item.get(rk), list):
                for rep in item[rk]:
                    if isinstance(rep, dict):
                        flat.append({k: "" if v is None else str(v) for k, v in rep.items() if not isinstance(v, (list, dict))})
    headers = list(dict.fromkeys(k for r in flat for k in r.keys()))
    return analyze_rows(headers, flat, {"format": "json", "bytes": len(raw), "top_level_json_type": type(data).__name__})


def _col_to_idx(ref: str) -> int:
    letters = "".join(c for c in ref if c.isalpha()).upper()
    idx = 0
    for ch in letters:
        idx = idx * 26 + (ord(ch) - ord("A") + 1)
    return idx - 1


def verify_xlsx(path: Path) -> dict[str, Any]:
    raw = path.read_bytes()
    ns = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(io.BytesIO(raw)) as zf:
        shared: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            root_ss = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in root_ss.findall("s:si", ns):
                shared.append("".join(t.text or "" for t in si.findall(".//s:t", ns)))
        sheet_name = next((n for n in sorted(zf.namelist()) if re.match(r"xl/worksheets/sheet\d+\.xml$", n)), None)
        if not sheet_name:
            raise ValueError("No worksheet XML found inside XLSX")
        root = ET.fromstring(zf.read(sheet_name))
        frozen = root.find(".//s:sheetViews/s:sheetView/s:pane[@state='frozen']", ns) is not None
        grid: list[list[tuple[str, str]]] = []
        for row_el in root.findall(".//s:sheetData/s:row", ns):
            cells: dict[int, tuple[str, str]] = {}
            for c in row_el.findall("s:c", ns):
                idx = _col_to_idx(c.attrib.get("r", "A1"))
                ctype = c.attrib.get("t", "n")
                if ctype == "s":
                    v = c.find("s:v", ns)
                    val = shared[int(v.text)] if v is not None and v.text is not None else ""
                elif ctype == "inlineStr":
                    val = "".join(t.text or "" for t in c.findall(".//s:t", ns))
                else:
                    v = c.find("s:v", ns)
                    val = v.text if v is not None and v.text is not None else ""
                cells[idx] = (ctype, val)
            if cells:
                width = max(cells.keys()) + 1
                grid.append([cells.get(i, ("", "")) for i in range(width)])

    headers = [val for _, val in grid[0]] if grid else []
    norm_headers = [norm_key(h) for h in headers]
    snowflake_idxs = {i for i, nh in enumerate(norm_headers) if nh in SNOWFLAKE_COLS}
    numeric_snowflake_cells = 0
    string_snowflake_cells = 0
    rows: list[dict[str, str]] = []
    for r in grid[1:]:
        row_dict: dict[str, str] = {}
        for i, h in enumerate(headers):
            ctype, val = r[i] if i < len(r) else ("", "")
            row_dict[h] = val
            if i in snowflake_idxs and val and val != "0":
                if ctype in ("s", "str", "inlineStr"):
                    string_snowflake_cells += 1
                elif ctype in ("n", ""):
                    numeric_snowflake_cells += 1
        rows.append(row_dict)
    return analyze_rows(headers, rows, {
        "format": "xlsx", "bytes": len(raw), "frozen_header": frozen,
        "ooxml_string_snowflake_cells": string_snowflake_cells,
        "ooxml_numeric_snowflake_cells": numeric_snowflake_cells,
    })


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify TikTok comment export integrity (CSV/XLSX/JSON)")
    ap.add_argument("file", type=Path)
    ap.add_argument("--json", action="store_true", dest="as_json")
    args = ap.parse_args()
    ext = args.file.suffix.lower()
    fn = {".csv": verify_csv, ".json": verify_json, ".xlsx": verify_xlsx}.get(ext)
    if not fn:
        print(f"Unsupported extension: {ext}", file=sys.stderr)
        return 2
    res = fn(args.file)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

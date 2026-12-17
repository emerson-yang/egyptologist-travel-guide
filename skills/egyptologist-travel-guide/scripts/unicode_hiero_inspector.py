#!/usr/bin/env python3
"""Inspect Egyptian-hieroglyph Unicode text without external dependencies.

This is a deterministic helper for code points and basic Gardiner-style names.
It does NOT translate Egyptian and does NOT replace Unikemet/TLA verification.

Optionally pass --unikemet PATH to enrich results from Unicode Unikemet.txt.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import unicodedata
from pathlib import Path

BASE_START = 0x13000
BASE_END = 0x1342F
CTRL_START = 0x13430
CTRL_END = 0x1345F
EXT_START = 0x13460
EXT_END = 0x143FF


def gardiner_from_unicode_name(name: str) -> str | None:
    prefix = "EGYPTIAN HIEROGLYPH "
    if not name.startswith(prefix):
        return None
    code = name[len(prefix):]
    m = re.fullmatch(r"([A-Z]+)(\d+)([A-Z]*)", code)
    if not m:
        return None
    category, number, suffix = m.groups()
    # Unicode uses AA for Gardiner category Aa.
    if category == "AA":
        category = "Aa"
    return f"{category}{int(number)}{suffix}"


def classify(cp: int) -> str:
    if BASE_START <= cp <= BASE_END:
        return "Egyptian Hieroglyphs (basic block)"
    if CTRL_START <= cp <= CTRL_END:
        return "Egyptian Hieroglyph Format Control"
    if EXT_START <= cp <= EXT_END:
        return "Egyptian Hieroglyphs Extended-A"
    return "Other"


def load_unikemet(path: Path | None) -> dict[int, dict[str, list[str]]]:
    if path is None:
        return {}
    data: dict[int, dict[str, list[str]]] = {}
    with path.open("r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip("\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t", 2)
            if len(parts) != 3 or not parts[0].startswith("U+"):
                continue
            try:
                cp = int(parts[0][2:], 16)
            except ValueError:
                continue
            tag, value = parts[1], parts[2]
            data.setdefault(cp, {}).setdefault(tag, []).append(value)
    return data


def inspect(text: str, unikemet: dict[int, dict[str, list[str]]]) -> list[dict[str, object]]:
    out: list[dict[str, object]] = []
    for idx, ch in enumerate(text):
        cp = ord(ch)
        try:
            uname = unicodedata.name(ch)
        except ValueError:
            uname = "UNASSIGNED/UNKNOWN IN LOCAL UNICODE DATABASE"
        item: dict[str, object] = {
            "index": idx,
            "char": ch,
            "codepoint": f"U+{cp:04X}",
            "block": classify(cp),
            "unicode_name": uname,
            "local_unicode_version": unicodedata.unidata_version,
        }
        gardiner = gardiner_from_unicode_name(uname)
        if gardiner:
            item["gardiner_from_unicode_name"] = gardiner
        if cp in unikemet:
            fields = unikemet[cp]
            for tag in (
                "kEH_Cat",
                "kEH_Desc",
                "kEH_Func",
                "kEH_FVal",
                "kEH_UniK",
                "kEH_JSesh",
                "kEH_HG",
                "kEH_IFAO",
                "kEH_Core",
                "kEH_NoMirror",
                "kEH_NoRotate",
            ):
                if tag in fields:
                    item[tag] = fields[tag]
        out.append(item)
    return out


def print_table(rows: list[dict[str, object]]) -> None:
    # Source catalogues can disagree; never relabel a JSesh entry as Gardiner.
    headers = ["idx", "char", "codepoint", "block", "Gardiner_from_Unicode_name",
               "JSesh", "Hieroglyphica", "IFAO", "name", "local_unicode_version"]
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(headers)
    for row in rows:
        values = [row["index"], row["char"], row["codepoint"], row["block"],
                  row.get("gardiner_from_unicode_name", ""),
                  row.get("kEH_JSesh", []), row.get("kEH_HG", []),
                  row.get("kEH_IFAO", []), row["unicode_name"],
                  row["local_unicode_version"]]
        writer.writerow([",".join(value) if isinstance(value, list) else value
                         for value in values])


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect Egyptian-hieroglyph Unicode code points")
    parser.add_argument("text", nargs="?", help="Unicode hieroglyph text; if omitted, read stdin")
    parser.add_argument("--json", action="store_true", help="emit JSON instead of a TSV-like table")
    parser.add_argument("--unikemet", type=Path, help="optional path to Unicode Unikemet.txt")
    args = parser.parse_args()

    text = args.text if args.text is not None else sys.stdin.read().rstrip("\n")
    if not text:
        parser.error("no input text")

    unikemet = load_unikemet(args.unikemet)
    rows = inspect(text, unikemet)
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        print_table(rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

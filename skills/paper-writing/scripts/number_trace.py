#!/usr/bin/env python3
"""List the numbers in a text that appear in none of its sources.

This local check flags candidates for manual verification, without printing surrounding text.

  number_trace.py abstract.md --source READOUT.md --source main_table.csv
  number_trace.py report.md --source runs/summary.json --ignore 0.50,100

A text number counts as traced when some source number rounds to it at the text's precision;
percent and proportion are treated as the same quantity (72% matches 0.719 and 71.9%). A fraction
such as 12/20 must appear in a source as that fraction. Left out: integers below --ignore-below
(default 10), years, and digits inside names (Model3, top-5).
Traced is weaker than correct: the number may sit in another row or condition, so pass the one
table a claim comes from when that matters. Exit 0 when every number is traced, 1 otherwise.
"""
from __future__ import annotations

import argparse
import bisect
import re
import sys
from pathlib import Path

FRACTION = re.compile(r"(?<![\w/.])(\d+)\s*/\s*(\d+)(?![\w/]|\.\d)")
NUMBER = re.compile(r"(?<![\w.])(\d[\d,]*\.\d+|\d[\d,]*)(\s?[%％])?")


def source_numbers(text: str) -> tuple[list[float], set[str]]:
    fractions = {f"{a}/{b}" for a, b in re.findall(r"(\d+)\s*/\s*(\d+)", text)}
    values = []
    for raw in re.findall(r"\d[\d,]*\.\d+|\d[\d,]*", text):
        try:
            value = float(raw.replace(",", ""))
        except ValueError:
            continue
        values.append(value)
        if 0 <= value <= 1:
            values.append(value * 100)  # a proportion in the source, a percent in the text
        if value <= 100:
            values.append(value / 100)
    return sorted(values), fractions


def traced(raw: str, values: list[float]) -> bool:
    raw = raw.replace(",", "")
    decimals = len(raw.split(".")[1]) if "." in raw else 0
    value, half = float(raw), 0.5 * 10 ** -decimals + 1e-9
    at = bisect.bisect_left(values, value - half)
    return at < len(values) and values[at] <= value + half


def text_numbers(line: str, ignore_below: int, ignore: set[str]):
    """(token, kind) for each number worth tracing on this line."""
    taken = []
    for match in FRACTION.finditer(line):
        taken.append(match.span())
        token = f"{match.group(1)}/{match.group(2)}"
        if token not in ignore:
            yield token, "fraction", match.start()
    for match in NUMBER.finditer(line):
        start, end = match.span(1)
        if any(a <= start < b for a, b in taken):
            continue
        before, after = line[max(0, start - 2):start], line[end:end + 1]
        if re.search(r"[A-Za-z]-$", before) or re.match(r"[A-Za-z_]", after):
            continue  # part of a name or a unit: Model-2, 16GB
        raw = match.group(1)
        if not raw.strip(",") or raw in ignore or raw.replace(",", "") in ignore or re.fullmatch(r"\d{4}\.\d{4,5}", raw):
            continue  # skipped by request, or an arXiv identifier
        percent = bool(match.group(2))
        plain = raw.replace(",", "")
        if "." not in plain and not percent:
            number = int(plain)
            if number < ignore_below or (1900 <= number <= 2100 and len(plain) == 4):
                continue
        yield raw + ("%" if percent else ""), "number", start


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("text", help="abstract, summary or report to check")
    parser.add_argument("--source", action="append", required=True, help="readout, table or results file; repeatable")
    parser.add_argument("--ignore-below", type=int, default=10)
    parser.add_argument("--ignore", default="", help="literal numbers to skip, comma separated")
    args = parser.parse_args(argv)
    values, fractions = [], set()
    for name in args.source:
        more, fracs = source_numbers(Path(name).read_text(encoding="utf-8", errors="replace"))
        values += more
        fractions |= fracs
    values.sort()
    ignore = {item.strip() for item in args.ignore.split(",") if item.strip()}
    checked, missing = 0, []
    for lineno, line in enumerate(Path(args.text).read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        for token, kind, _ in text_numbers(line, args.ignore_below, ignore):
            checked += 1
            found = token in fractions if kind == "fraction" else traced(token.rstrip("%"), values)
            if not found:
                missing.append(f"L{lineno}  {token:>10s}")
    for row in missing:
        print(row)
    print(f"number_trace: {checked} numbers checked against {len(args.source)} source(s), {len(missing)} found in none")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())

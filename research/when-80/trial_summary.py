#!/usr/bin/env python3
"""Aggregate small A/B pilot responses. Do not commit completed CSV files."""
import csv
import sys

KEY = {"q1": "B", "q2": "B", "q3": "C"}

def summarize(path):
    groups = {"A": [], "B": []}
    seen_codes = set()
    with open(path, encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not (set(KEY) | {"version"}).issubset(reader.fieldnames or []):
            raise ValueError("Missing version or question columns")
        for line, row in enumerate(reader, 2):
            if None in row:
                raise ValueError(f"Row {line}: more fields than columns. Quote commas in comments.")
            version = (row.get("version") or "").strip().upper()
            if not version and not any((v or "").strip() for v in row.values()):
                continue
            if version not in groups:
                raise ValueError(f"Row {line}: version must be A or B")
            code = (row.get("participant_code") or "").strip().upper()
            if code and code in seen_codes:
                raise ValueError(f"Row {line}: repeated participant code")
            if code:
                seen_codes.add(code)
            answers = {q: (row.get(q) or "").strip().upper() for q in KEY}
            if any(v not in ("A", "B", "C", "") for v in answers.values()):
                raise ValueError(f"Row {line}: invalid answer")
            conf = (row.get("confidence") or "").strip()
            if conf and conf not in ("1", "2", "3", "4", "5"):
                raise ValueError(f"Row {line}: confidence must be 1 to 5")
            groups[version].append((sum(answers[q] == KEY[q] for q in KEY),
                                    answers["q1"] == "B",
                                    int(conf) if conf else None,
                                    sum(v == "" for v in answers.values())))
    if not groups["A"] and not groups["B"]:
        print("No responses recorded in this file.")
        return
    print("Exploratory pilot only. These descriptive counts do not establish causation.")
    for version, data in groups.items():
        if not data:
            print(f"Version {version}: no participants recorded")
            continue
        n = len(data)
        confidence = [v[2] for v in data if v[2] is not None]
        print(f"Version {version}: n={n}; Q1 correct={sum(v[1] for v in data)}/{n}; "
              f"mean score={sum(v[0] for v in data)/n:.2f}/3; "
              f"skipped answer cells={sum(v[3] for v in data)}; "
              f"sheets missing at least one answer={sum(v[3] > 0 for v in data)}")
        if confidence:
            print(f"  Confidence mean={sum(confidence)/len(confidence):.2f}/5, "
                  f"n={len(confidence)}")
    print("Keep participant-level responses private. Report limitations and actual counts.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 trial_summary.py private_responses.csv")
    try:
        summarize(sys.argv[1])
    except (OSError, ValueError) as exc:
        sys.exit(f"Cannot summarize: {exc}")

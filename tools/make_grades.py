"""Render GRADES.md from grades.csv (stdlib only).

Usage: python tools/make_grades.py   (run from anywhere)
"""
import csv
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def pct(row):
    if row["percent"]:
        return float(row["percent"])
    if row["score"] and row["out_of"]:
        return float(row["score"]) / float(row["out_of"]) * 100
    return None


def main():
    with open(ROOT / "grades.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    cats = OrderedDict()
    for r in rows:
        cats.setdefault(r["category"], []).append(r)

    out = ["# Grades", "",
           "CS 3800 Theory of Computation, Fall 2026. Generated from `grades.csv` by `tools/make_grades.py`.", "",
           "## Summary", "",
           "| Category | Weight | Graded | Average |",
           "|---|---|---|---|"]
    for cat, items in cats.items():
        scored = [p for p in (pct(r) for r in items) if p is not None]
        avg = f"{sum(scored) / len(scored):.1f}%" if scored else "pending"
        out.append(f"| {cat} | {items[0]['weight'] or '-'} | {len(scored)}/{len(items)} | {avg} |")

    out += ["", "## All items", "",
            "| Category | Item | Score | Percent | Source |",
            "|---|---|---|---|---|"]
    for r in rows:
        item = f"[{r['item']}]({r['folder']}/)" if r["folder"] else r["item"]
        score = f"{r['score']} / {r['out_of']}" if r["score"] else "-"
        p = pct(r)
        out.append(f"| {r['category']} | {item} | {score} | {f'{p:.1f}%' if p is not None else '-'} | {r['source']} |")

    out += ["", "**Final grade:** In progress", "",
            "Scores marked Gradescope were entered manually from Gradescope. "
            "Weights are from the course syllabus.", ""]
    (ROOT / "GRADES.md").write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    main()

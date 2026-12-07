#!/usr/bin/env python3
"""Compare deux crawls (avant / après), produits par crawl.py en .csv ou .xlsx.

Usage : python3 compare.py avant.xlsx apres.xlsx [--out diff.md]
Signale : URLs disparues, nouvelles, changements de statut, de title, de canonical, de meta robots.
"""
import argparse, csv, sys

KEYS = ["statut", "title", "canonical", "meta_robots"]


def load(p):
    if p.endswith(".xlsx"):
        import openpyxl
        ws = openpyxl.load_workbook(p, read_only=True).worksheets[0]
        rows = list(ws.iter_rows(values_only=True))
        h = [str(x) for x in rows[0]]
        return {r[0]: dict(zip(h, [str(x or "") for x in r])) for r in rows[1:] if r and r[0]}
    with open(p, encoding="utf-8-sig") as f:
        return {r["url"]: r for r in csv.DictReader(f)}


def main():
    a = argparse.ArgumentParser(); a.add_argument("avant"); a.add_argument("apres"); a.add_argument("--out", default="-")
    o = a.parse_args()
    A, B = load(o.avant), load(o.apres)
    lost = sorted(set(A) - set(B)); new = sorted(set(B) - set(A))
    ch = []
    for u in sorted(set(A) & set(B)):
        for k in KEYS:
            if (A[u].get(k) or "") != (B[u].get(k) or ""):
                ch.append((u, k, A[u].get(k, ""), B[u].get(k, "")))
    md = ["# Comparaison avant / après", "", f"Avant : {len(A)} URLs. Après : {len(B)} URLs.", "",
          f"- URLs absentes du second crawl : {len(lost)}", f"- Nouvelles URLs : {len(new)}", f"- Changements : {len(ch)}", ""]
    if lost:
        md += ["## URLs absentes", ""] + [f"- {u}" for u in lost[:200]] + [""]
    if ch:
        md += ["## Changements", "", "| URL | Champ | Avant | Après |", "|---|---|---|---|"]
        md += [f"| {u} | {k} | {x} | {y} |" for u, k, x, y in ch[:300]] + [""]
    md += ["Une URL absente n'est pas forcément perdue : vérifier sa redirection avec `crawl.py --mapping` (G-40)."]
    t = "\n".join(md)
    print(t) if o.out == "-" else open(o.out, "w", encoding="utf-8").write(t)


if __name__ == "__main__":
    main()

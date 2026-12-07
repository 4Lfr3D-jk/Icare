#!/usr/bin/env python3
"""Crawl léger d'un site (même hôte), ou vérification d'une liste d'URLs (mapping de migration).

Python standard (openpyxl facultatif pour la sortie .xlsx). Lecture seule, respecte robots.txt,
une requête par seconde par défaut. Sans rendu JavaScript.

Usage :
  python3 crawl.py https://exemple.com --max 300 --out crawl.xlsx
  python3 crawl.py --list urls.txt --out verif.xlsx         (une URL par ligne)
  python3 crawl.py --mapping mapping.csv --out mapping.xlsx  (colonnes : ancienne,nouvelle)
Sortie : .xlsx si openpyxl est installé, sinon .csv.
"""
import argparse, csv, sys, time, urllib.robotparser
from collections import Counter, deque
from urllib.parse import urljoin, urlsplit, urldefrag
sys.path.insert(0, __import__("os").path.dirname(__file__))
from page_facts import P, fetch, UA  # noqa: E402

COLS = ["url", "statut", "url_finale", "sauts", "title", "canonical", "canonical_ok", "meta_robots", "h1_nb", "liens_entrants", "attendu", "verdict"]


def analyse_url(url):
    st, final, headers, html, hops = fetch(url)
    p = P(); p.feed(html)
    f = p.f
    can = urljoin(final, f["canonical"][0]) if f["canonical"] else ""
    robots = ", ".join(f["meta"].get("robots", []) + ([headers.get("X-Robots-Tag")] if headers.get("X-Robots-Tag") else []))
    links = []
    for h, _ in f["links"]:
        u = urldefrag(urljoin(final, h))[0]
        if u.startswith("http"):
            links.append(u)
    return {"url": url, "statut": st, "url_finale": final, "sauts": len(hops), "title": f["title"],
            "canonical": can, "canonical_ok": (not can) or can.rstrip("/") == final.rstrip("/"),
            "meta_robots": robots, "h1_nb": len(f["h"]["h1"])}, links


def crawl(start, maxn, delay):
    host = urlsplit(start).netloc
    rp = urllib.robotparser.RobotFileParser(urljoin(start, "/robots.txt"))
    try:
        rp.read()
    except Exception:
        pass
    seen, q, rows, inl = {start}, deque([start]), [], Counter()
    while q and len(rows) < maxn:
        u = q.popleft()
        if not rp.can_fetch(UA, u):
            rows.append({"url": u, "statut": "bloqué robots.txt", "sauts": 0}); continue
        r, links = analyse_url(u)
        rows.append(r)
        for l in links:
            if urlsplit(l).netloc == host:
                inl[l] += 1
                if l not in seen:
                    seen.add(l); q.append(l)
        time.sleep(delay)
    for r in rows:
        r["liens_entrants"] = inl.get(r["url"], 0)
    return rows


def flags(rows, check_dup=True):
    out = []
    titles = Counter(r.get("title") for r in rows if r.get("title"))
    for r in rows:
        v = []
        st = r.get("statut")
        if st != 200: v.append(str(st) if not isinstance(st, int) else f"statut {st}")
        if r.get("sauts", 0) > 1: v.append(f"chaîne de {r['sauts']} redirections (G-40)")
        if "noindex" in (r.get("meta_robots") or "").lower(): v.append("noindex")
        if r.get("canonical_ok") is False: v.append("canonical vers une autre URL")
        if st == 200 and not r.get("title"): v.append("title manquant")
        if check_dup and r.get("title") and titles[r["title"]] > 1: v.append("title dupliqué")
        if st == 200 and r.get("h1_nb") == 0: v.append("aucun H1")
        if r.get("attendu") and r.get("url_finale", "").rstrip("/") != r["attendu"].rstrip("/"):
            v.append("destination différente du mapping")
        r["verdict"] = "; ".join(v) or "ok"
        out.append(r)
    return out


def save(rows, path):
    if path.endswith(".xlsx"):
        try:
            import openpyxl
            wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Crawl"; ws.append(COLS)
            for r in rows: ws.append([str(r.get(c, "")) for c in COLS])
            ws2 = wb.create_sheet("Synthèse"); ws2.append(["Constat", "Nombre"])
            for k, n in Counter(x for r in rows for x in r["verdict"].split("; ")).most_common(): ws2.append([k, n])
            wb.save(path); return path
        except ImportError:
            path = path[:-5] + ".csv"
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, COLS, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    return path


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("start", nargs="?")
    a.add_argument("--list"); a.add_argument("--mapping")
    a.add_argument("--max", type=int, default=200); a.add_argument("--delay", type=float, default=1.0)
    a.add_argument("--out", default="crawl.xlsx")
    o = a.parse_args()
    if o.mapping:
        rows = []
        with open(o.mapping, encoding="utf-8-sig") as f:
            for line in csv.reader(f):
                if len(line) >= 2 and line[0].startswith("http"):
                    r, _ = analyse_url(line[0]); r["attendu"] = line[1]; rows.append(r); time.sleep(o.delay)
    elif o.list:
        rows = []
        for u in open(o.list, encoding="utf-8"):
            u = u.strip()
            if u.startswith("http"):
                r, _ = analyse_url(u); rows.append(r); time.sleep(o.delay)
    elif o.start:
        rows = crawl(o.start, o.max, o.delay)
    else:
        sys.exit(__doc__)
    rows = flags(rows, check_dup=not (o.mapping or o.list))
    p = save(rows, o.out)
    c = Counter(x for r in rows for x in r["verdict"].split("; "))
    print(f"{len(rows)} URLs -> {p}")
    for k, n in c.most_common(): print(f"  {k} : {n}")


if __name__ == "__main__":
    main()

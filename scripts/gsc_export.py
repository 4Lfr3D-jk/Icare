#!/usr/bin/env python3
"""Analyse d'un export Search Console (Performances).

Entrée : fichier .xlsx exporté depuis Search Console, ou dossier / .zip de CSV
(Requêtes, Pages, Pays, Appareils, Graphique / Dates, Filtres), en français ou en anglais.
Sortie : rapport Markdown (tableaux de 5 colonnes au plus) et, si demandé, classeur .xlsx.

Usage :
  python3 gsc_export.py export.xlsx --brand "marque,ma marque" --out rapport.md [--xlsx analyse.xlsx]

Seuils d'opportunité : conventions du skill (HYPOTHÈSE), ajustables par options.
Rien ici n'est une prédiction de trafic.
"""
import argparse, csv, io, os, re, statistics, sys, zipfile
from datetime import date, timedelta
from urllib.parse import urlsplit

KINDS = {
    "queries": ["requêtes", "requetes", "top queries", "queries", "requêtes les plus fréquentes"],
    "pages": ["pages les plus populaires", "top pages", "pages", "page"],
    "countries": ["pays", "countries", "country"],
    "devices": ["appareil", "appareils", "device", "devices"],
    "dates": ["date", "dates", "graphique", "chart"],
    "filters": ["filtre", "filtres", "filters", "filter"],
}


def kind_of(header0, name=""):
    h = (header0 or "").strip().lower()
    n = (name or "").strip().lower()
    for k, keys in KINDS.items():
        if h in keys:
            return k
    for k, keys in KINDS.items():
        if any(n.startswith(x) for x in keys):
            return k
    return None


def num(v):
    if v is None or v == "":
        return 0.0
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip().replace(" ", "").replace(" ", "")
    pct = s.endswith("%")
    s = s.rstrip("%").replace(",", ".")
    try:
        x = float(s)
    except ValueError:
        return 0.0
    return x / 100 if pct else x


def load_tables(path):
    """Retourne {kind: [rows]} ; chaque row = liste de valeurs, 1re ligne = en-tête."""
    tables = {}

    def add(name, rows):
        rows = [r for r in rows if r and any(c not in (None, "") for c in r)]
        if not rows:
            return
        k = kind_of(str(rows[0][0]), name)
        if k and k not in tables:
            tables[k] = rows

    if path.lower().endswith(".xlsx"):
        try:
            import openpyxl
        except ImportError:
            sys.exit("openpyxl requis pour lire un .xlsx (pip install openpyxl), ou exporter en CSV.")
        import warnings
        warnings.filterwarnings("ignore")
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        for ws in wb.worksheets:
            add(ws.title, [list(r) for r in ws.iter_rows(values_only=True)])
    elif path.lower().endswith(".zip"):
        with zipfile.ZipFile(path) as z:
            for n in z.namelist():
                if n.lower().endswith(".csv"):
                    txt = z.read(n).decode("utf-8-sig")
                    add(os.path.basename(n), list(csv.reader(io.StringIO(txt))))
    elif os.path.isdir(path):
        for n in sorted(os.listdir(path)):
            if n.lower().endswith(".csv"):
                with open(os.path.join(path, n), encoding="utf-8-sig") as f:
                    add(n, list(csv.reader(f)))
    else:
        sys.exit("Format non reconnu : .xlsx, .zip ou dossier de CSV attendu.")
    return tables


def metric_rows(rows):
    """[(clé, clics, impressions, ctr, position)]"""
    out = []
    for r in rows[1:]:
        if r[0] in (None, ""):
            continue
        out.append((str(r[0]).strip(), num(r[1]), num(r[2]), num(r[3]), num(r[4])))
    return out


def pct(x):
    return f"{x * 100:.1f} %".replace(".", ",")


def fmt(x, d=0):
    s = f"{x:,.{d}f}".replace(",", " ")
    return s.replace(".", ",")


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def is_brand(q, brands):
    ql = q.lower()
    return any(b and b in ql for b in brands)


def norm_path(u):
    p = urlsplit(u)
    path = p.path.lower().rstrip("/") or "/"
    return path


def analyse(t, brands, min_pos, max_pos, top):
    rep = ["# Analyse de l'export Search Console", ""]
    xl = {}
    # Filtres
    if "filters" in t:
        f = [(str(r[0]), str(r[1])) for r in t["filters"][1:] if r and r[0]]
        rep += ["## Périmètre de l'export", "", table(["Filtre", "Valeur"], f), ""]
    # Dates / tendance
    total_clicks = total_impr = None
    if "dates" in t:
        d = []
        for r in t["dates"][1:]:
            try:
                dt = date.fromisoformat(str(r[0])[:10])
            except ValueError:
                continue
            d.append((dt, num(r[1]), num(r[2]), num(r[4])))
        d.sort()
        if d:
            total_clicks = sum(x[1] for x in d)
            total_impr = sum(x[2] for x in d)
            last = d[-1][0]
            def win(a, b):
                s = [x for x in d if a < x[0] <= b]
                c, i = sum(x[1] for x in s), sum(x[2] for x in s)
                pos = sum(x[3] * x[2] for x in s) / i if i else 0
                return c, i, pos, len(s)
            cur = win(last - timedelta(days=90), last)
            prev = win(last - timedelta(days=180), last - timedelta(days=90))
            yoy = win(last - timedelta(days=455), last - timedelta(days=365))
            rows = []
            for lab, w in [("90 derniers jours", cur), ("90 jours précédents", prev), ("Même période il y a un an", yoy)]:
                if w[3] >= 60:
                    rows.append((lab, fmt(w[0]), fmt(w[1]), pct(w[0] / w[1]) if w[1] else "-", fmt(w[2], 1)))
                else:
                    rows.append((lab, "N/V", "N/V", "-", "données insuffisantes"))
            rep += ["## Tendance", "", f"Du {d[0][0]} au {last}. Totaux : {fmt(total_clicks)} clics, {fmt(total_impr)} impressions.", "",
                    table(["Période", "Clics", "Impressions", "CTR", "Position moy."], rows), "",
                    "Position moyenne pondérée par les impressions. Une hausse d'impressions avec baisse de position peut venir de nouvelles requêtes, pas d'une perte.", ""]
    # Requêtes
    if "queries" in t:
        q = metric_rows(t["queries"])
        qc, qi = sum(x[1] for x in q), sum(x[2] for x in q)
        b = [x for x in q if is_brand(x[0], brands)]
        nb = [x for x in q if not is_brand(x[0], brands)]
        rep += ["## Requêtes", ""]
        if total_clicks:
            rep += [f"Les {len(q)} requêtes exportées couvrent {pct(qc / total_clicks)} des clics et {pct(qi / total_impr)} des impressions totales. Le reste correspond aux requêtes anonymisées ou hors export : ne pas conclure sur ce qui n'est pas visible.", ""]
        if brands:
            bc, bi = sum(x[1] for x in b), sum(x[2] for x in b)
            rep += [table(["Segment", "Requêtes", "Clics", "Impressions", "CTR"],
                          [("Marque", len(b), fmt(bc), fmt(bi), pct(bc / bi) if bi else "-"),
                           ("Hors marque", len(nb), fmt(qc - bc), fmt(qi - bi), pct((qc - bc) / (qi - bi)) if qi - bi else "-")]), ""]
        else:
            rep += ["Marque non fournie (--brand) : pas de séparation marque / hors marque.", ""]
        top_nb = sorted(nb, key=lambda x: -x[1])[:top]
        rep += ["### Top requêtes hors marque (clics)", "", table(["Requête", "Clics", "Impressions", "CTR", "Position"],
                [(x[0], fmt(x[1]), fmt(x[2]), pct(x[3]), fmt(x[4], 1)) for x in top_nb]), ""]
        # opportunités
        if nb:
            p75 = statistics.quantiles([x[2] for x in nb], n=4)[2] if len(nb) >= 4 else 0
            opp = sorted([x for x in nb if min_pos <= x[4] <= max_pos and x[2] >= p75], key=lambda x: -x[2])[:top]
            rep += [f"### Opportunités : positions {min_pos} à {max_pos}, impressions dans le quart supérieur (HYPOTHÈSE, seuils ajustables)", "",
                    table(["Requête", "Impressions", "Clics", "CTR", "Position"], [(x[0], fmt(x[2]), fmt(x[1]), pct(x[3]), fmt(x[4], 1)) for x in opp]) if opp else "Aucune.", "",
                    "À vérifier avant d'agir : l'intention de chaque requête correspond-elle à l'offre ? (règle de pertinence, `modes/brief.md`). Une requête très générique à fort volume peut être hors cible.", ""]
            # CTR bas relatif dans le top 3
            top3 = [x for x in nb if x[4] <= 3 and x[2] >= 50]
            if len(top3) >= 5:
                med = statistics.median(x[3] for x in top3)
                low = sorted([x for x in top3 if x[3] < med / 2], key=lambda x: -x[2])[:top]
                if low:
                    rep += ["### Bien classées mais peu cliquées (CTR < moitié de la médiane du site en top 3 ; HYPOTHÈSE)", "",
                            table(["Requête", "Impressions", "CTR", "Médiane site", "Position"], [(x[0], fmt(x[2]), pct(x[3]), pct(med), fmt(x[4], 1)) for x in low]), "",
                            "Causes possibles à vérifier : title et extrait (G-27, G-28), fonctions IA ou SERP enrichie qui répondent directement, intention différente.", ""]
        xl["Requêtes"] = [["Requête", "Clics", "Impressions", "CTR", "Position", "Marque"]] + [[x[0], x[1], x[2], x[3], x[4], is_brand(x[0], brands)] for x in q]
    # Pages
    if "pages" in t:
        p = metric_rows(t["pages"])
        rep += ["## Pages", "", table(["Page", "Clics", "Impressions", "CTR", "Position"],
                [(urlsplit(x[0]).path or "/", fmt(x[1]), fmt(x[2]), pct(x[3]), fmt(x[4], 1)) for x in sorted(p, key=lambda x: -x[1])[:top]]), ""]
        groups = {}
        for x in p:
            groups.setdefault(norm_path(x[0]), []).append(x)
        dup = [(k, v) for k, v in groups.items() if len(v) > 1]
        hosts = {urlsplit(x[0]).scheme + "://" + urlsplit(x[0]).netloc for x in p}
        withq = [x for x in p if urlsplit(x[0]).query]
        rep += ["### Signaux de doublons d'URL", ""]
        sig = []
        if len(hosts) > 1:
            sig.append(("Plusieurs hôtes ou protocoles", ", ".join(sorted(hosts)), "G-26, G-34"))
        if dup:
            sig.append(("Même chemin sous plusieurs formes (casse, slash final)", f"{len(dup)} cas, ex. {dup[0][0]}", "G-26, G-34"))
        if withq:
            sig.append(("URLs à paramètres qui reçoivent des impressions", f"{len(withq)} URLs", "G-34, G-42"))
        rep += [table(["Signal", "Constat", "Règles"], sig) if sig else "Aucun signal évident dans les pages exportées.", ""]
        prefixes = {}
        for x in p:
            seg = (urlsplit(x[0]).path.strip("/").split("/") or [""])[0]
            prefixes.setdefault(seg, [0, 0.0, 0.0])
            prefixes[seg][0] += 1; prefixes[seg][1] += x[1]; prefixes[seg][2] += x[2]
        rows = sorted(prefixes.items(), key=lambda kv: -kv[1][2])[:top]
        rep += ["### Répartition par premier segment d'URL", "", "Utile pour repérer d'anciennes sections encore visibles (ex. après une migration).", "",
                table(["Segment", "Pages", "Clics", "Impressions"], [("/" + k if k else "/ (racine)", v[0], fmt(v[1]), fmt(v[2])) for k, v in rows]), ""]
        xl["Pages"] = [["Page", "Clics", "Impressions", "CTR", "Position"]] + [list(x) for x in p]
    for k, lab in [("countries", "Pays"), ("devices", "Appareils")]:
        if k in t:
            r = metric_rows(t[k])
            tc = sum(x[1] for x in r) or 1
            rep += [f"## {lab}", "", table([lab, "Clics", "Part des clics", "CTR", "Position"],
                    [(x[0], fmt(x[1]), pct(x[1] / tc), pct(x[3]), fmt(x[4], 1)) for x in sorted(r, key=lambda x: -x[1])[:10]]), ""]
    rep += ["## Limites", "",
            "- L'export ne croise pas requêtes et pages : la cannibalisation se vérifie dans Search Console (onglet Requêtes filtré par page) ou par API.",
            "- Requêtes anonymisées absentes ; positions moyennes ; données de la période exportée seulement.",
            "- Les seuils d'opportunité sont des conventions du skill (HYPOTHÈSE).", ""]
    return "\n".join(rep), xl


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("export")
    a.add_argument("--brand", default="", help="termes de marque séparés par des virgules")
    a.add_argument("--out", default="-")
    a.add_argument("--xlsx", default="")
    a.add_argument("--min-pos", type=float, default=4)
    a.add_argument("--max-pos", type=float, default=20)
    a.add_argument("--top", type=int, default=15)
    o = a.parse_args()
    brands = [b.strip().lower() for b in o.brand.split(",") if b.strip()]
    t = load_tables(o.export)
    if not t:
        sys.exit("Aucun onglet reconnu dans l'export.")
    md, xl = analyse(t, brands, o.min_pos, o.max_pos, o.top)
    if o.out == "-":
        print(md)
    else:
        open(o.out, "w", encoding="utf-8").write(md)
    if o.xlsx:
        import openpyxl
        wb = openpyxl.Workbook(); wb.remove(wb.active)
        for name, rows in xl.items():
            ws = wb.create_sheet(name)
            for r in rows:
                ws.append(r)
        wb.save(o.xlsx)


if __name__ == "__main__":
    main()

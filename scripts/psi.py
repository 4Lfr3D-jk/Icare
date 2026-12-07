#!/usr/bin/env python3
"""PageSpeed Insights API v5 : données terrain (CrUX) et labo (Lighthouse) pour une ou plusieurs URLs.

Python standard. Clé API facultative mais recommandée (variable PSI_KEY ou --key).
Usage : python3 psi.py https://exemple.com/ [https://exemple.com/b ...] [--strategy mobile|desktop]
Seuils "bon" (G-31) : LCP <= 2,5 s, INP < 200 ms, CLS < 0,1.
"""
import argparse, json, os, sys, urllib.parse, urllib.request

API = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed"
FIELD = {"LARGEST_CONTENTFUL_PAINT_MS": "LCP (ms)", "INTERACTION_TO_NEXT_PAINT": "INP (ms)",
         "CUMULATIVE_LAYOUT_SHIFT_SCORE": "CLS (x100)"}


def run(url, strategy, key):
    q = {"url": url, "strategy": strategy, "category": "performance"}
    if key:
        q["key"] = key
    with urllib.request.urlopen(API + "?" + urllib.parse.urlencode(q), timeout=120) as r:
        d = json.load(r)
    out = {"url": url, "strategy": strategy}
    for scope, lab in (("loadingExperience", "page"), ("originLoadingExperience", "origine")):
        m = d.get(scope, {}).get("metrics", {})
        out["terrain_" + lab] = {FIELD[k]: (m[k]["percentile"], m[k]["category"]) for k in FIELD if k in m} or "aucune donnée terrain"
    lh = d.get("lighthouseResult", {})
    out["labo_score_performance"] = round((lh.get("categories", {}).get("performance", {}).get("score") or 0) * 100)
    au = lh.get("audits", {})
    out["labo"] = {k: au.get(k, {}).get("displayValue") for k in ("largest-contentful-paint", "cumulative-layout-shift", "total-blocking-time")}
    return out


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("urls", nargs="+")
    a.add_argument("--strategy", default="mobile", choices=["mobile", "desktop"])
    a.add_argument("--key", default=os.environ.get("PSI_KEY", ""))
    o = a.parse_args()
    res = []
    for u in o.urls:
        try:
            res.append(run(u, o.strategy, o.key))
        except Exception as e:
            res.append({"url": u, "erreur": str(e)})
    print(json.dumps(res, ensure_ascii=False, indent=1))
    print("\nLes données terrain (CrUX) priment sur le labo pour juger les Core Web Vitals (G-31).", file=sys.stderr)


if __name__ == "__main__":
    main()

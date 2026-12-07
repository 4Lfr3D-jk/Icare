#!/usr/bin/env python3
"""Faits SEO d'une page (HTML source, sans rendu JavaScript) et règles robots.txt des robots IA.

Python standard uniquement. Lecture seule. Nécessite un accès réseau au site.
Usage : python3 page_facts.py https://exemple.com/page [--json]
Limite : le contenu injecté en JavaScript n'est pas vu (comparer avec l'extraction navigateur,
`references/parcours-navigateur.md`, ou l'inspection d'URL de Search Console).
"""
import json, re, sys, urllib.request, urllib.robotparser
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit

UA = "Mozilla/5.0 (compatible; icare-audit/2.2; lecture seule)"
AI_BOTS = ["Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot",
           "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Google-Extended"]


class Redir(urllib.request.HTTPRedirectHandler):
    def __init__(self):
        self.hops = []
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        self.hops.append((code, newurl))
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(url, timeout=20):
    h = Redir()
    op = urllib.request.build_opener(h)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "fr,en;q=0.8"})
    try:
        r = op.open(req, timeout=timeout)
        body = r.read(3_000_000)
        cs = r.headers.get_content_charset() or "utf-8"
        return r.status, r.geturl(), dict(r.headers), body.decode(cs, "replace"), h.hops
    except urllib.error.HTTPError as e:
        return e.code, url, dict(e.headers or {}), "", h.hops


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.f = {"title": "", "meta": {}, "canonical": [], "hreflang": [], "h": {"h1": [], "h2": []},
                  "jsonld_raw": [], "img": 0, "img_noalt": 0, "links": [], "lang": ""}
        self._in = None; self._buf = []; self._ld = False
    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "html":
            self.f["lang"] = a.get("lang", "")
        elif tag == "title":
            self._in = "title"; self._buf = []
        elif tag == "meta":
            k = (a.get("name") or a.get("property") or "").lower()
            if k:
                self.f["meta"].setdefault(k, []).append(a.get("content", ""))
        elif tag == "link":
            rel = (a.get("rel") or "").lower()
            if "canonical" in rel:
                self.f["canonical"].append(a.get("href", ""))
            if "alternate" in rel and a.get("hreflang"):
                self.f["hreflang"].append((a["hreflang"], a.get("href", "")))
        elif tag in ("h1", "h2"):
            self._in = tag; self._buf = []
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self._ld = True; self._buf = []
        elif tag == "img":
            self.f["img"] += 1
            if not (a.get("alt") or "").strip():
                self.f["img_noalt"] += 1
        elif tag == "a" and a.get("href"):
            self.f["links"].append((a["href"], (a.get("rel") or "").lower()))
    def handle_endtag(self, tag):
        if self._in == tag:
            txt = re.sub(r"\s+", " ", "".join(self._buf)).strip()
            if tag == "title":
                self.f["title"] = txt
            else:
                self.f["h"][tag].append(txt[:150])
            self._in = None
        elif tag == "script" and self._ld:
            self.f["jsonld_raw"].append("".join(self._buf)); self._ld = False
    def handle_data(self, d):
        if self._in or self._ld:
            self._buf.append(d)


def ld_types(raw):
    out = []
    def walk(x):
        if isinstance(x, list):
            for y in x: walk(y)
        elif isinstance(x, dict):
            if "@type" in x: out.append(x["@type"] if isinstance(x["@type"], str) else "/".join(x["@type"]))
            for k in ("@graph", "mainEntity", "itemListElement"):
                if k in x: walk(x[k])
    for r in raw:
        try:
            walk(json.loads(r))
        except Exception:
            out.append("JSON-LD invalide")
    return out


def robots_check(url):
    root = "{0.scheme}://{0.netloc}".format(urlsplit(url))
    st, _, _, txt, _ = fetch(root + "/robots.txt")
    rp = urllib.robotparser.RobotFileParser()
    rp.parse(txt.splitlines() if st == 200 else [])
    dedicated = {b: bool(re.search(r"(?im)^\s*user-agent:\s*" + re.escape(b) + r"\s*$", txt)) for b in AI_BOTS}
    return {"robots_status": st,
            "bots": {b: {"autorisé": rp.can_fetch(b, url), "règle dédiée": dedicated[b]} for b in AI_BOTS},
            "sitemaps": re.findall(r"(?im)^\s*sitemap:\s*(\S+)", txt)}


def facts(url):
    st, final, headers, html, hops = fetch(url)
    p = P(); p.feed(html)
    f = p.f
    host = urlsplit(final).netloc
    internal = [h for h, _ in f["links"] if urlsplit(urljoin(final, h)).netloc == host]
    text = re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<(script|style).*?</\1>", " ", html))
    return {
        "url": url, "statut": st, "url_finale": final,
        "redirections": [{"code": c, "vers": u} for c, u in hops],
        "x_robots_tag": headers.get("X-Robots-Tag", ""),
        "title": f["title"], "title_longueur": len(f["title"]),
        "meta_description": f["meta"].get("description", []),
        "meta_robots": f["meta"].get("robots", []) + f["meta"].get("googlebot", []) + f["meta"].get("bingbot", []),
        "canonical": f["canonical"],
        "canonical_auto_referent": bool(f["canonical"]) and urljoin(final, f["canonical"][0]).rstrip("/") == final.split("#")[0].rstrip("/"),
        "lang": f["lang"], "hreflang": f["hreflang"],
        "h1": f["h"]["h1"], "h2": f["h"]["h2"][:15],
        "og_image": bool(f["meta"].get("og:image")),
        "jsonld_types": ld_types(f["jsonld_raw"]),
        "images": f["img"], "images_sans_alt": f["img_noalt"],
        "liens_internes": len(internal), "liens_nofollow": sum(1 for _, r in f["links"] if "nofollow" in r),
        "mots_html_source": len(text.split()),
        "robots_txt": robots_check(final),
        "limite": "HTML source sans rendu JavaScript",
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    print(json.dumps(facts(sys.argv[1]), ensure_ascii=False, indent=1))

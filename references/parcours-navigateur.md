# Parcours navigateur (N1)

Lecture seule, dans la session de l'utilisateur (règle commune 9). Pour chaque écran : noter l'outil, l'écran, la période, les filtres et la date de lecture. Si un écran est inaccessible, demander un export plutôt que de contourner.

Hors Claude : même parcours avec le navigateur de l'agent, ou export fourni par l'utilisateur.

## Faits d'une page publique (extraction DOM)

Exécuter ce script dans l'onglet de la page (lecture seule). Ne pas renvoyer d'URL contenant des paramètres de requête : seulement les chemins et les noms de paramètres.

```js
const q=(s,a)=>[...document.querySelectorAll(s)].map(e=>a?e.getAttribute(a):e.textContent.trim().slice(0,120));
const ld=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>{try{const j=JSON.parse(s.textContent);const t=x=>Array.isArray(x)?x.map(t):(x['@graph']?x['@graph'].map(g=>g['@type']):x['@type']);return t(j)}catch(e){return 'invalide'}});
const L=[...document.links].filter(a=>a.host===location.host);
const P=new Set();L.forEach(a=>{for(const k of new URL(a.href).searchParams.keys())P.add(k)});
const robots=await fetch('/robots.txt').then(r=>r.ok?r.text():'HTTP '+r.status).catch(()=>'ERR');
JSON.stringify({path:location.pathname,title:document.title,titleLen:document.title.length,
 desc:q('meta[name=description]','content'),robots:q('meta[name=robots]','content'),
 canonicalPath:q('link[rel=canonical]','href').map(h=>new URL(h).pathname),
 hreflang:[...document.querySelectorAll('link[rel=alternate][hreflang]')].map(l=>l.hreflang),
 lang:document.documentElement.lang,h1:q('h1'),h2:q('h2').slice(0,15),
 ogImage:q('meta[property="og:image"]','content').length>0,jsonld:ld,
 images:document.images.length,imgNoAlt:[...document.images].filter(i=>!i.alt||!i.alt.trim()).length,
 internalLinks:L.length,paramNames:[...P].slice(0,15),
 words:document.body.innerText.split(/\s+/).length,
 robotsTxtAI:['GPTBot','OAI-SearchBot','ChatGPT-User','ClaudeBot','Claude-SearchBot','Claude-User','PerplexityBot','Google-Extended','Bingbot'].map(b=>b+':'+(new RegExp('user-agent:\\s*'+b,'i').test(robots)?'règle dédiée':'défaut *')),
 robotsTxtHead:robots.slice(0,800)})
```

Le nombre de mots est un repère descriptif, jamais une cible (G-04, G-29).

## Fiches de lecture par outil

| Outil | Écran | Relever | Sert au mode |
|---|---|---|---|
| Search Console | Performances > Résultats de recherche (16 mois) | Requêtes, pages, pays, appareils ; onglet Requêtes filtré par page pour la cannibalisation | Mots-clés, Brief, Audit, Mesure |
| Search Console | Performances > IA générative ; Discover | Impressions et clics des fonctions IA ; Discover | GEO, Média |
| Search Console | Inspection de l'URL | Statut d'indexation, canonical choisi par Google vs déclaré, date de crawl, page rendue | Technique, Audit |
| Search Console | Pages (indexation), Sitemaps | Motifs d'exclusion, URLs soumises vs indexées | Technique, Migration |
| Search Console | Core Web Vitals, Expérience | Groupes d'URLs mauvaises / à améliorer | Technique |
| Search Console | Paramètres > contrôle "Search generative AI" | Inclus ou exclu | GEO, Média (G-35, G-37) |
| Bing Webmaster Tools | Performances, Performance IA, Rapports SEO, Liens entrants, Recherche de mots-clés | Requêtes Bing, citations IA, erreurs agrégées, backlinks, volumes Bing | Mots-clés, GEO, Audit |
| Keyword Planner | Découvrir de nouveaux mots-clés | Idées et fourchettes de volume, pays et langue paramétrés | Mots-clés (ESTIMATION OUTIL, Google Ads) |
| Google Trends | Comparaison, pays | Tendance relative sur 12 mois et 5 ans | Mots-clés |
| PageSpeed Insights | Mobile puis ordinateur | Données terrain (si disponibles) puis labo : LCP, INP, CLS | Technique (G-31) |
| Test des résultats enrichis | URL | Types détectés, erreurs, avertissements | Technique, E-commerce |
| Business Profile | Fiche, Avis, Performances | Complétude, catégories, avis et réponses, appels, itinéraires | Local (G-45) |
| Merchant Center | Produits, Problèmes | Produits refusés, écarts prix ou disponibilité | E-commerce (G-43) |

## Exports acceptés à la place du navigateur

Si l'utilisateur fournit un export (Search Console, Bing WMT, crawl Screaming Frog, Keyword Planner), il vaut lecture N1 pour la période exportée. Analyse : `scripts/gsc_export.py` pour Search Console (mode Données dans `modes/donnees.md`).

# Mode Données (export fourni ou script)

Quand l'utilisateur fournit un export (Search Console, Bing WMT, crawl) ou qu'un script peut tourner (N2). Un export vaut lecture N1 pour sa période.

## Scripts (`scripts/`, Python 3, sans dépendance sauf openpyxl pour Excel)

| Script | Usage | Réseau |
|---|---|---|
| `gsc_export.py` | Analyse d'un export Performances Search Console (.xlsx, .zip ou dossier CSV) : tendance, marque / hors marque, opportunités, doublons d'URL, segments, pays, appareils | Non |
| `page_facts.py` | Faits SEO d'une page (HTML source) + robots.txt par robot IA | Oui |
| `crawl.py` | Crawl léger du site, ou vérification d'une liste d'URLs ou d'un mapping de migration | Oui |
| `psi.py` | PageSpeed Insights API : données terrain et labo | Oui |
| `compare.py` | Comparaison de deux crawls (avant / après) | Non |

Si le réseau est bloqué (bac à sable), seuls `gsc_export.py` et `compare.py` tournent ; pour le reste, passer par le navigateur (`parcours-navigateur.md`) ou demander un export.

## Analyse d'un export Search Console

| # | Étape | Règles |
|---|---|---|
| 1 | Lancer `gsc_export.py export.xlsx --brand "termes de marque" --out rapport.md --xlsx analyse.xlsx` | |
| 2 | Lire le périmètre (filtres, période) et la part des clics couverte par les requêtes exportées | G-15 |
| 3 | Interpréter la tendance avec prudence : saisonnalité, core updates (G-33), changements de site | G-33 |
| 4 | Pour chaque opportunité, vérifier l'intention et la pertinence pour la marque avant de la retenir | G-03, G-13 |
| 5 | Signaux de doublons ou anciennes sections encore visibles : vérifier redirections et canonicals | G-26, G-34, G-40 |
| 6 | Pages à fortes impressions et CTR bas : vérifier title, extrait, fonctions IA de la SERP | G-27, G-28 |
| 7 | Livrable : constats, plan d'action ordonné, contrôles d'échec (`modes/mesure.md`) | |

## Limites à rappeler dans le livrable
- L'export ne croise pas requêtes et pages (cannibalisation non mesurable sans filtrage par page).
- Requêtes anonymisées absentes ; positions moyennes.
- Seuils d'opportunité = conventions du skill (HYPOTHÈSE).

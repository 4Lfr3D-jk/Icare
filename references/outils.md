# Outils par niveau

Vérifié le 2026-12-01. Les quotas et offres gratuites changent : les revérifier en mode Veille avant de les citer comme chiffres. "Existence vérifiée" signifie que l'outil et sa fonction ont été confirmés, pas ses limites actuelles.

## Gratuits

| Outil | Niveau | Donnée fournie | Limite | Lecture | Statut |
|---|---|---|---|---|---|
| Search Console (Performances) | N1, N2 | Requêtes, pages, clics, impressions, position, pays, appareils ; rapport IA générative ; Discover | Seulement les requêtes où le site apparaît | Navigateur ou API | DOCUMENTÉ (G-15, G-44) |
| Search Console (Inspection d'URL, Indexation) | N1, N2 | Statut, canonical choisi, rendu | Une URL à la fois (navigateur) | Navigateur ou API | DOCUMENTÉ (S-G17) |
| Bing Webmaster Tools | N1, N2 | Performances, rapports SEO/GEO, performance IA, backlinks du site, recherche de mots-clés (données Bing) | Données Bing seulement | Navigateur ou API | Existence vérifiée (S-B5, blog Bing) |
| Google Keyword Planner | N1 | Idées et volumes | Fourchettes larges sans dépense publicitaire (OBSERVÉ, à reconfirmer) | Navigateur | Existence vérifiée |
| Google Trends | N0, N1 | Tendance relative, comparaison, par pays | Pas de volume absolu | Navigateur ou lecture web | Existence vérifiée |
| Autocomplétion, "Autres questions posées", recherches associées | N0 | Formulations réelles | Pas de volume, personnalisation possible | Lecture web | Méthode |
| PageSpeed Insights | N0, N1, N2 | Lighthouse (labo) + données terrain CrUX | Une URL par analyse | Navigateur ou API | DOCUMENTÉ (G-31) |
| Lighthouse (outils de développement Chrome) | N1 | Performance, accessibilité, bonnes pratiques | Mesure de labo | Navigateur | Existence vérifiée |
| Test des résultats enrichis, Schema Markup Validator | N0, N1 | Validité du balisage | Une URL à la fois | Navigateur | Existence vérifiée |
| Business Profile | N1 | Fiche, avis, performances locales | Compte du propriétaire | Navigateur | DOCUMENTÉ (G-45) |
| Merchant Center | N1 | Flux produits, problèmes, fiches gratuites | Compte du marchand | Navigateur | DOCUMENTÉ (G-43) |
| Screaming Frog (version gratuite) | Manuel | Crawl, statuts, titles, canonicals | 500 URLs (à reconfirmer) | Export fourni par l'utilisateur | Existence vérifiée |
| Ahrefs Webmaster Tools | N1 | Audit et backlinks des sites vérifiés | Sites de l'utilisateur seulement | Navigateur | Existence vérifiée |
| Versions gratuites de Semrush, Ahrefs, Ubersuggest | N1 | Volumes, difficulté, aperçu concurrent | Quotas journaliers ; ESTIMATION OUTIL | Navigateur | Existence vérifiée, quotas non vérifiés |

## Scripts du skill (N2)

`gsc_export.py`, `page_facts.py`, `crawl.py`, `psi.py`, `compare.py` : voir `modes/donnees.md`. Testés sur un site local le 2026-12-01 ; pas encore sur un site réel (réseau bloqué dans le bac à sable de test).

## Payants (N3, facultatifs)

| Outil | Donnée | Accès | Statut |
|---|---|---|---|
| DataForSEO | Volumes, SERP, positions, backlinks | API ou MCP | Existence vérifiée (utilisé par claude-seo) |
| Ahrefs | Backlinks, mots-clés concurrents, difficulté | API ou MCP officiel | Existence vérifiée (utilisé par claude-seo) |
| Semrush | Mots-clés, concurrents, positions | API ; MCP à vérifier | À vérifier |
| SE Ranking | Positions, mots-clés | API | Existence vérifiée (utilisé par claude-seo) |
| Screaming Frog (licence) | Crawl complet, rendu JavaScript | Ligne de commande ; MCP à vérifier | À vérifier |
| Moz | Autorité, liens | API | Existence vérifiée (utilisé par claude-seo) |

Tout chiffre issu de ces outils : ESTIMATION OUTIL (nom, date).

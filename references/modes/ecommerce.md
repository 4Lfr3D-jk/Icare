# Mode E-commerce

## Checklist

| # | Contrôle | Méthode | Règles |
|---|---|---|---|
| 1 | Balisage produit adapté : fiche marchand (achat possible) ou extrait produit (sans achat) | Lecture du JSON-LD, test des résultats enrichis | G-43 |
| 2 | Prix, disponibilité, devise balisés identiques à l'affichage | Comparer balisage et page | G-43, G-17, G-32 |
| 3 | Balisage dans le HTML initial | HTML source vs rendu | G-43, G-18 |
| 4 | Flux Merchant Center cohérent avec le site (N1) | Lecture Merchant Center | G-43 |
| 5 | Navigation à facettes : URLs filtrées à indexer ou non, décidé explicitement | Lister les paramètres, lire robots.txt | G-42 |
| 6 | Si facettes indexables : séparateur `&`, ordre constant, pas de doublon, 404 si aucun résultat | Tester quelques combinaisons | G-42 |
| 6b | Pagination des catégories : URL unique par page, canonical propre à chaque page (jamais vers la page 1), liens `<a href>` séquentiels | Lire 2 pages paginées | G-46 |
| 7 | Une URL par produit, variantes consolidées | Canonical, liens internes | G-26, G-34, B-03 |
| 8 | Descriptions propres, pas copiées du fournisseur, relues si générées | Échantillon de fiches | G-03, G-38, G-09 (scraping) |
| 9 | Catégories avec contenu utile et maillage vers les produits | Lecture | G-18, G-30 |
| 10 | Produits épuisés ou supprimés : statut cohérent (disponibilité, 404 ou 410, redirection vers un équivalent réel) | Échantillon | B-06, G-40 |
| 11 | Images produit : nettes, alt descriptif ; images générées par IA marquées selon les règles Merchant Center | Échantillon | G-30, S-G20 |

## Contrôles d'échec
- Rapport fiches marchand de Search Console : erreurs en hausse.
- Crawl : explosion du nombre d'URLs à paramètres.
- Merchant Center : produits refusés pour incohérence prix ou disponibilité.

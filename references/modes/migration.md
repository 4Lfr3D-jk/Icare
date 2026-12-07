# Mode Migration (refonte, changement de CMS, de domaine ou d'URL)

Faire un changement à la fois quand c'est possible : domaine, puis CMS, puis gabarit (S-G18, recommandation de découpage).

## Avant

| # | Action | Méthode | Règles |
|---|---|---|---|
| 1 | Photo de l'existant | Liste des URLs (sitemap, Search Console pages, logs, liens entrants), statut, title, canonical, hreflang, données structurées. N0 : sitemap et pages connues ; N1 : exports Search Console ; N2 : script ; N3 : crawl complet | G-39 |
| 2 | Pages à forte valeur | Pages avec impressions, clics, liens entrants, conversions | G-39 |
| 3 | Mapping | Une ligne par ancienne URL : nouvelle URL équivalente, ou 404 / 410 si le contenu disparaît. Inclure images, PDF, CSS, JS | G-39 |
| 4 | Nouveau site | Canonical auto-référent, hreflang, liens internes vers les nouvelles URLs, sitemap des nouvelles URLs, robots.txt prêt pour le lancement, Search Console vérifiée pour toutes les variantes | G-39, G-34 |
| 5 | Blocages de développement | Lister les `noindex` et règles robots.txt à retirer au lancement | G-41 |

## Lancement

| # | Action | Règles |
|---|---|---|
| 6 | Redirections permanentes côté serveur (301 ou 308), une étape, pas de redirection en masse vers l'accueil | G-40, B-04 |
| 7 | Tester un échantillon : statut, destination, canonical, `noindex` | G-40 |
| 8 | Changement d'adresse dans Search Console seulement si changement de domaine ou sous-domaine | G-41 |
| 9 | Nouveau sitemap soumis (Google, Bing), IndexNow | G-41, B-02 |

## Après

| # | Action | Règles |
|---|---|---|
| 10 | Suivi : Search Console (indexation, performances), logs, analytics ; trafic de l'ancien en baisse, du nouveau en hausse | G-41 |
| 11 | Photo après et comparaison avec la photo avant : URLs perdues, statuts, titles, canonicals | G-39 |
| 12 | Conserver les redirections au moins un an | G-40 |
| 13 | Mettre à jour liens externes importants et campagnes | G-41 |

## Contrôles d'échec

| Signal | Seuil d'alerte (HYPOTHÈSE, à adapter) | Action |
|---|---|---|
| URLs du mapping en 404 non voulues | Plus de 0 sur les pages à forte valeur | Corriger la redirection |
| Chaînes de redirection | Plus de 3 sauts | Raccourcir (G-40) |
| Pages encore en `noindex` | Plus de 0 | Retirer (G-41) |
| Clics totaux Search Console | Baisse persistante au-delà de quelques semaines | Revoir mapping et indexation |

## Outillage
- Photo avant / après : `scripts/crawl.py` puis `scripts/compare.py`.
- Vérification du mapping : `scripts/crawl.py --mapping mapping.csv` (destination, chaînes, statuts).
- Anciennes sections encore visibles : `scripts/gsc_export.py` (répartition par segment d'URL).

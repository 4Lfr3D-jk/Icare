# Mode Mots-clés

Objectif : une liste de requêtes réelles, regroupées par intention, rattachées à une page (existante ou à créer), priorisées. Aucun volume inventé.

## Étapes

| # | Étape | N0 | N1 / N2 | N3 | Règles |
|---|---|---|---|---|---|
| 1 | Graines | Offre, questions des équipes commerciales et support, pages existantes | + requêtes Search Console de la thématique | + mots-clés des concurrents | G-03, G-13 |
| 2 | Expansion | Autocomplétion, "Autres questions posées", recherches associées, dans la langue et le pays du marché | + Keyword Planner, recherche de mots-clés Bing | + bases de mots-clés | Méthode (HYPOTHÈSE d'efficacité) |
| 3 | Intention | Lire la SERP de chaque requête tête : type de pages, format, présence d'AI Overview | idem | idem | G-03 |
| 4 | Regroupement | Recoupement de SERP : deux requêtes vont dans le même groupe si leurs top 10 partagent au moins 3 URLs | idem | + outil de clustering (ESTIMATION OUTIL) | HYPOTHÈSE (convention du skill, seuil ajustable) |
| 5 | Rattachement | Un groupe = une page. Page existante qui couvre l'intention : mettre à jour, pas créer | + Search Console : URL qui reçoit déjà les impressions | idem | G-12, G-26, B-03, B-15 |
| 6 | Priorisation | Score qualitatif (voir ci-dessous) | + impressions et position réelles | + volume et difficulté (ESTIMATION OUTIL) | HYPOTHÈSE (grille du skill) |

## Priorisation sans outil payant

| Critère | Question | Note |
|---|---|---|
| Valeur métier | La requête mène-t-elle à l'offre ? | 0 à 2 |
| Légitimité | La marque peut-elle apporter un angle non-commodity ? (G-13) | 0 à 2 |
| Accessibilité | Le top 10 contient-il des pages comparables à ce que la marque peut produire ? | 0 à 2 |
| Signal de demande | Présence d'impressions (Search Console), tendance stable ou en hausse (Trends), autocomplétion | 0 à 2 |

Total sur 8. C'est une convention du skill (HYPOTHÈSE), pas une prédiction de trafic.

## Interdits
- Une page par variante de requête (G-12).
- Traduire des mots-clés pour un autre marché : rechercher dans la langue native (`modes/international.md`).
- Présenter un volume d'outil comme un fait.

## Sortie (tableau)

| Groupe | Requêtes | Intention | Page cible (existante / à créer) | Signal de demande et source | Priorité /8 | Niveau de preuve |
|---|---|---|---|---|---|---|

Terminer par : données manquantes, proxy utilisé, règles (IDs).

## Outillage
- N1 : `parcours-navigateur.md` (Search Console, Keyword Planner, Bing WMT, Trends).
- Export Search Console fourni : `scripts/gsc_export.py` (`modes/donnees.md`) pour les graines, la séparation marque / hors marque et les opportunités.

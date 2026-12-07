# Mode Mesure

## Indicateurs par objectif

| Objectif | Indicateur | Source | Règles |
|---|---|---|---|
| Indexation | Pages indexées vs soumises | Search Console, Bing WMT | G-01 |
| Visibilité Search | Impressions, position moyenne par groupe de requêtes | Search Console | G-15 |
| Trafic Search | Clics, CTR | Search Console, analytics | G-15 |
| Visibilité IA Google | Rapport "Generative AI performance" | Search Console | G-15 |
| Visibilité IA Bing / Copilot | Performance IA | Bing WMT | B-24 |
| Trafic ChatGPT | `utm_source=chatgpt.com` | Analytics | I-06 |
| Discover | Impressions, clics | Search Console | G-44 |
| Local | Appels, itinéraires, vues de fiche | Business Profile | G-45 |
| Technique | Core Web Vitals (terrain) | Search Console, PageSpeed | G-31 |
| Business | Conversions issues de l'organique | Analytics | HYPOTHÈSE (choix de la marque) |

## Contrôle d'échec (obligatoire pour chaque recommandation importante)

| Champ | Contenu |
|---|---|
| Ce qui devrait bouger | Indicateur et sens attendu |
| Délai d'observation | Ex. après réindexation ; après une core update attendre au moins une semaine (G-33) |
| Signal d'échec | Ce qui indiquerait que la recommandation n'a pas marché |
| Décision si échec | Annuler, ajuster ou approfondir |

## Visibilité IA : protocole manuel (sans score inventé)

1. Fixer 10 à 20 requêtes par marché, issues du mode Mots-clés (questions réelles, comparatifs, "meilleur X pour Y").
2. Pour chaque assistant testé (AI Overviews, AI Mode, Copilot, ChatGPT search, Perplexity) : noter la date, le pays, la langue, la présence de la marque, la source citée (URL), l'exactitude de ce qui est dit.
3. Répéter à intervalle fixe, mêmes requêtes, mêmes conditions.
4. Rapporter des constats (présent / absent, source citée, erreur factuelle), jamais un score agrégé de "visibilité IA" : aucun fournisseur ne publie ses critères de sélection (I-10), et les réponses varient selon l'utilisateur.

Niveau de preuve des constats : OBSERVÉ (relevé du skill, daté), non généralisable.

## Avant / après
Pour toute action de masse (migration, refonte de gabarit, nettoyage) : figer une photo avant (indicateurs ci-dessus + liste d'URLs), comparer après le délai d'observation.

## Outillage
Avant / après : `scripts/crawl.py` + `scripts/compare.py` pour l'état technique ; deux exports Search Console analysés avec `scripts/gsc_export.py` pour la performance.

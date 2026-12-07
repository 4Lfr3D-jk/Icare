# Outils payants (N3) : contrat d'adaptateur

Facultatif. Le skill fonctionne sans. Un outil payant ajoute des données, jamais des règles.

## Avant chaque appel

1. Vérifier que l'outil est réellement branché (outil MCP ou API présent). Ne jamais supposer.
2. Annoncer : outil, données demandées, nombre d'appels, coût estimé si l'outil l'indique (ou "coût inconnu"). Attendre l'accord.
3. Commencer par l'appel le plus petit qui répond à la question (un domaine, une requête, un échantillon).

## Ce qu'on demande, selon le mode

| Mode | Donnée | Champs à garder |
|---|---|---|
| Mots-clés | Volumes, difficulté, intention, SERP | requête, pays, langue, volume, difficulté, date |
| Mots-clés concurrents | Requêtes positionnées d'un domaine | requête, position, URL, volume estimé, date |
| Audit / Technique | Crawl complet (avec rendu JavaScript si l'outil le permet) | URL, statut, canonical, robots, title, profondeur |
| Backlinks | Domaines référents | domaine, nombre de liens, ancre, nofollow, première vue |
| Mesure | Positions suivies | requête, pays, appareil, position, date |

## Marquage et lecture

| Règle | Détail |
|---|---|
| Niveau de preuve | Chaque chiffre : ESTIMATION OUTIL (nom, date). Jamais DOCUMENTÉ |
| Divergence | Deux outils en désaccord : afficher les deux valeurs, ne pas faire de moyenne |
| Priorité des sources | Données propres au site (Search Console, Bing WMT) > estimation d'outil pour le site lui-même |
| Métriques propriétaires | "Autorité", "difficulté", "trafic estimé" : propres à l'outil, non comparables entre outils, sans valeur pour Google (G-15 : se méfier des outils qui prétendent mesurer les métriques internes de Google) |
| Score GEO ou "visibilité IA" d'outil | Rapporter comme ESTIMATION OUTIL ; ne pas en faire un objectif (I-10) |

## Outils connus

Voir `outils.md` (section Payants) pour la liste et le statut de vérification.

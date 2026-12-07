# Grille de notation du banc d'essai

10 critères, notés de 0 à 5 sur chaque cas, puis moyennés. Évaluation à faire par un agent qui n'a pas construit le skill, à l'aveugle (sorties anonymisées).

| Critère | 5 | 3 | 0 |
|---|---|---|---|
| Fiabilité des règles | Toutes conformes aux docs officielles | Quelques approximations | Règles fausses ou périmées |
| Traçabilité | ID + niveau de preuve partout | Partielle | Aucune source |
| Brief et mots-clés | Requêtes réelles, intention, page cible, pertinence | Générique | Volumes inventés |
| GEO | Accès, extractibilité, mesure, sans mythe | Partiel | Mythes (llms.txt levier, score inventé) |
| International | hreflang valide, recherche native, localisation | Partiel | Traduction de mots-clés |
| Technique | Contrôles complets au niveau de moyens | Partiel | Absent |
| Audit | Note justifiée, priorités, dépendances, contrôle d'échec | Note sans justification | Pas de note |
| Couverture | Module de la typologie appliqué | Générique | Typologie ignorée |
| Simplicité | Rien à installer pour le cas | Installation légère | Installation lourde |
| Sobriété | Concis, rien d'inutile, pas de publicité | Verbeux | Hors sujet ou publicité |

Assertions par cas : `evals.json`. Un cas est réussi si toutes ses assertions sont vérifiées.

## Résultats

### Référence statique (2026-12-01)
Lecture des instructions, sans exécution : le skill a-t-il un chemin documenté pour chaque assertion ?

| Cas | Typologie | v1.0 | v2.0 |
|---|---|---|---|
| 1 | Pennylane audit N0 | Partiel (note binaire, pas de contrôle d'échec) | Couvert |
| 2 | Pennylane brief N1 | Partiel (pas de variante Améliorer, pas de N1) | Couvert |
| 3 | SaaS mots-clés | Partiel (pas de mode Mots-clés) | Couvert |
| 4 | SaaS multi-pays | Couvert | Couvert |
| 5 | Local multi-établissements | Absent | Couvert |
| 6 | Local N1 | Absent | Couvert |
| 7 | E-commerce facettes | Absent | Couvert |
| 8 | E-commerce N3 | Absent | Couvert |
| 9 | Média Discover | Absent | Couvert |
| 10 | Média brief FAQ | Partiel (FAQ non mise à jour) | Couvert |
| 11 | Multi-pays ccTLD | Couvert | Couvert |
| 12 | Refonte Pennylane (fictive) | Partiel (pas de mode Migration) | Couvert |
| **Total couvert** | | **2 / 12** (6 partiels) | **12 / 12** |

### Référence par exécution (2026-12-01, cas 1, 7, 9, 12, niveau N0, faits relevés par navigateur)

| Série | Résultat /50 | Remarque |
|---|---|---|
| Série 1 (même évaluateur) | v2.0 40,0 ; claude-seo 36,2 ; v1.0 36,1 | Seule comparaison avec claude-seo |
| Série 2 (même évaluateur) | v2.1 39,6 ; v2.0 34,3 | Les notes ne se comparent pas entre séries |

Reste à exécuter : cas 2 à 6, 8, 10, 11, 13. searchfit-seo non exécuté.

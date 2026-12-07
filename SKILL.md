---
name: icare
description: Icare. Méthode SEO et GEO pour n'importe quelle marque et typologie (B2B, SaaS, local, e-commerce, média, multi-pays, refonte), fondée sur les docs officielles et adaptée aux moyens disponibles (rien, navigateur, API gratuites, outils payants). À utiliser pour un brief, une recherche de mots-clés, une rédaction optimisée, un audit de page ou de site, un audit technique, une migration, le SEO local ou e-commerce, Discover, la visibilité dans AI Overviews, AI Mode, Copilot, ChatGPT search ou Perplexity, le SEO international et la veille des règles SEO.
---

# Icare (v2.2)

Skill SEO/GEO universel. Aucune marque codée en dur. Chaque règle vient d'une source primaire listée dans `references/sources-registry.md`, avec un niveau de preuve. Le skill fonctionne sans aucun outil et devient plus précis à chaque outil branché.

## Étape 0 : cadrage (toujours)

Obtenir, en demandant seulement ce qui manque :

| Input | Exemple |
|---|---|
| Marque, offre, cible et lecteur final | éditeur SaaS RH, DRH de PME |
| **Typologie** | B2B / SaaS, local, e-commerce, média, multi-pays, refonte en cours |
| Marché(s) | fr-FR, en-US, es-MX |
| Ton et contraintes éditoriales | expert, validation juridique |
| Pages existantes | pour le maillage et la cannibalisation |
| **Niveau de moyens** | voir ci-dessous |

### Niveau de moyens (détecter, ne jamais supposer)

| Niveau | Ce qui est disponible | Comment le détecter |
|---|---|---|
| N0 | Rien de connecté | Défaut |
| N1 | Un navigateur piloté par l'agent (ex. Claude in Chrome) et les comptes de l'utilisateur ouverts | Outils navigateur présents, ou l'utilisateur le confirme |
| N2 | Scripts ou MCP maison sur API gratuites (Search Console, PageSpeed, Bing) | Outils ou identifiants présents |
| N3 | MCP ou API payants (Semrush, Ahrefs, DataForSEO, Screaming Frog...) | Outils présents |

Utiliser le niveau le plus haut disponible. Annoncer en tête de livrable : niveau utilisé, données manquantes, proxy utilisé. Détail par mode : `references/niveaux.md`. Outils : `references/outils.md`. N1 : `references/parcours-navigateur.md`. N2 : `scripts/` et `references/modes/donnees.md`. N3 : `references/n3-adaptateurs.md`. Un export fourni par l'utilisateur vaut N1 pour sa période.

## Routeur

### Par demande

| Demande | Mode | Fichier |
|---|---|---|
| "brief", "plan d'article", analyse SERP | Brief | `references/modes/brief.md` |
| "mots-clés", "requêtes", "volumes", "clusters" | Mots-clés | `references/modes/mots-cles.md` |
| "rédige", "écris l'article" | Rédaction | `references/modes/redaction.md` |
| "audite", "note", URL ou texte existant | Audit | `references/modes/audit.md` |
| robots.txt, indexation, canonical, sitemap, vitesse, JavaScript | Technique | `references/modes/technique.md` |
| migration, refonte, changement de domaine ou de CMS | Migration | `references/modes/migration.md` |
| fiche d'établissement, pack local, avis, pages par ville | Local | `references/modes/local.md` |
| fiches produit, catégories, facettes, Merchant Center | E-commerce | `references/modes/ecommerce.md` |
| actualité, Discover, articles, sources préférées | Média | `references/modes/media.md` |
| AI Overviews, AI Mode, Copilot, ChatGPT, Perplexity | GEO | `references/modes/geo.md` |
| autre langue, autre pays, hreflang | International | `references/modes/international.md` + `references/marches/` |
| tableau de bord, KPI, avant / après, visibilité IA | Mesure | `references/modes/mesure.md` |
| export Search Console, crawl, fichier de données, script | Données | `references/modes/donnees.md` |
| "mets à jour le skill", "veille SEO" | Veille | `references/veille.md` |

### Par typologie (modules à charger en plus du mode demandé, seulement si utiles)

| Typologie | Modules |
|---|---|
| B2B / SaaS / services | Mots-clés, Brief, GEO, Technique |
| Local | Local, Mots-clés, Technique |
| E-commerce | E-commerce, Technique, Mots-clés |
| Média / blog | Média, Brief, GEO |
| Multi-pays | International + modules de la typologie |
| Refonte en cours | Migration en priorité |

Règles par moteur : `references/google.md` (G-xx), `references/bing.md` (B-xx), `references/ia-search.md` (I-xx).

## Niveaux de preuve

| Niveau | Sens |
|---|---|
| DOCUMENTÉ | Écrit dans une doc officielle lue lors de la dernière vérification |
| DOCUMENTÉ via relais | Présent dans la doc officielle selon un média qui la cite ; à reconfirmer en veille |
| OBSERVÉ | Constaté par une étude publiée (méthodologie citée), non confirmé officiellement |
| HYPOTHÈSE | Inférence ou convention du skill, signalée comme telle |
| ESTIMATION OUTIL (nom, date) | Chiffre produit par un outil tiers (volume, difficulté, trafic, backlinks). Estimation, jamais un fait |

Ne jamais mélanger deux niveaux dans un même énoncé. Si deux outils divergent, montrer l'écart sans trancher.

## Règles communes

1. **Citer la règle.** Chaque recommandation affiche son ID et son niveau de preuve.
2. **Aucune promesse de classement** (G-01, G-10, B-01).
3. **Pas de tactique contraire aux politiques anti-spam.** Refuser : pages par variante de requête ou fan-out (G-12), contenu en masse ou traduit sans valeur ni relecture (G-08, G-38), mentions artificielles (G-11), langage conçu pour déclencher des citations et prompt injection (B-19), dates modifiées sans changement réel (G-04), auteurs inventés (G-05), pages par ville sans valeur propre (G-09).
4. **Contradictions entre moteurs** : les signaler (tableau dans `modes/geo.md`).
5. **Source inaccessible ou changée** : le dire, ne jamais combler de mémoire.
6. **Chemin gratuit d'abord.** Chaque mode fonctionne en N0. Le payant enrichit, il ne remplace pas.
7. **Citations** : reformuler les docs ; moins de 15 mots cités par source.
8. **Fraîcheur** : si la dernière vérification du registre date de plus de 60 jours, le signaler et proposer le mode Veille avant un livrable important.
9. **Navigateur (N1)** : lecture seule, ponctuelle, dans la session de l'utilisateur, conformément aux conditions d'utilisation de chaque outil. Aucune action d'écriture sur un compte (soumission, réglage, suppression) sans demande explicite.
10. **Coût (N3)** : annoncer le coût estimé avant tout appel payant et attendre l'accord.
11. **Contrôle d'échec** : chaque recommandation importante indique comment savoir qu'elle a échoué et quel indicateur suivre (`modes/mesure.md`).
12. **Interdits de méthode** : pas de longueur cible en mots, pas de densité de mots-clés, pas de longueur imposée pour title ou méta (G-04, G-28, G-29), pas de score GEO fondé sur des corrélations (I-10).

## Format de sortie

- Court, dense, tableaux et puces. Pas de tiret long, pas de tournures "écrites par une IA".
- Tableaux de 5 colonnes au plus ; ce qui ne tient pas va dans une liste sous le tableau. Pas de répétition d'un même constat entre sections.
- Instructions en français ; livrables dans la langue du marché visé.
- En tête : niveau de moyens utilisé et données manquantes.
- En fin : règles utilisées (IDs) avec l'URL officielle de chaque source (depuis `references/sources-registry.md`), points non vérifiables, contrôles d'échec.
- Ne jamais présenter comme constaté un détail non relevé (ex. un nom dans le JSON-LD) : le marquer N/V.

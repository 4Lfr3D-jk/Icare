# Icare

Skill SEO et GEO universel, au format Agent Skills. Il guide un agent IA (Claude, ou tout agent qui lit ce format) sur un brief, une recherche de mots-clés, une rédaction, un audit de page ou de site, une migration, le SEO local, e-commerce ou international, et la visibilité dans les moteurs de réponse IA (AI Overviews, AI Mode, Copilot, ChatGPT search, Perplexity).

Version : 2.2. Historique : [`references/changelog.md`](references/changelog.md).

## Principes

- **Sources primaires.** Chaque règle renvoie à une documentation officielle (Google, Bing, moteurs IA), listée avec son niveau de preuve dans [`references/sources-registry.md`](references/sources-registry.md).
- **Aucune marque codée en dur.** Le skill s'adapte à la marque, à la typologie (B2B / SaaS, local, e-commerce, média, multi-pays, refonte) et au marché.
- **Adapté aux moyens disponibles.** Il fonctionne sans aucun outil et devient plus précis à chaque outil branché.
- **Pas de chiffre inventé.** Une donnée non relevée est signalée comme telle, une estimation d'outil est marquée avec sa source et sa date.

## Niveaux de moyens

| Niveau | Disponible | Détail |
|---|---|---|
| N0 | Rien de connecté | Méthode et raisonnement seuls |
| N1 | Un navigateur piloté par l'agent, ou un export fourni | [`references/parcours-navigateur.md`](references/parcours-navigateur.md) |
| N2 | Scripts sur API gratuites (Search Console, PageSpeed) | [`scripts/`](scripts/) et [`references/modes/donnees.md`](references/modes/donnees.md) |
| N3 | Outils payants (Semrush, Ahrefs, DataForSEO...) | [`references/n3-adaptateurs.md`](references/n3-adaptateurs.md) |

Le skill détecte le niveau disponible et l'annonce en tête de chaque livrable.

## Modes

Brief, Mots-clés, Rédaction, Audit, Technique, Migration, Local, E-commerce, Média, GEO, International, Mesure, Données, Veille. Le routeur est dans [`SKILL.md`](SKILL.md), le détail de chaque mode dans [`references/modes/`](references/modes/).

Marchés couverts : fr-FR, en-US, en-GB, es-ES, es-MX ([`references/marches/`](references/marches/), avec un modèle pour en ajouter).

## Installation

**Claude Code** : copier le dossier dans `~/.claude/skills/icare/` (ou dans `.claude/skills/` d'un projet).

**Claude (application)** : zipper le dossier `icare` et l'importer depuis les paramètres des skills.

**Autres agents** : le format Agent Skills est un dossier avec un `SKILL.md` en tête. Tout agent capable de lire ce fichier et les références qu'il cite peut l'utiliser.

## Scripts (niveau N2)

Python 3, bibliothèque standard. `openpyxl` est facultatif (sorties `.xlsx`, sinon `.csv`).

| Script | Rôle |
|---|---|
| `page_facts.py` | Faits SEO d'une page (HTML source) et règles robots.txt des robots IA |
| `crawl.py` | Crawl léger d'un site, vérification d'une liste d'URLs ou d'un mapping de migration |
| `compare.py` | Différences entre deux crawls (avant / après) |
| `gsc_export.py` | Analyse d'un export Search Console (Performances) |
| `psi.py` | PageSpeed Insights : données terrain et labo |

Les scripts sont en lecture seule, respectent robots.txt et n'exécutent pas le JavaScript des pages. L'usage de chaque script est décrit en tête de fichier.

**Statut :** les scripts n'ont pas encore été testés sur un site réel. Retours et corrections bienvenus.

## Banc d'essai

[`evals/`](evals/) contient les cas de test et la grille de notation utilisés pour comparer les versions du skill.

## Limites

- Le skill ne remplace pas la documentation officielle : en cas de doute, la source citée fait foi.
- Les quotas des outils gratuits ne sont pas vérifiés.
- Un diagnostic produit par le skill n'est ni une garantie de positionnement ni une prédiction de trafic.

## Licence

MIT, voir [`LICENSE`](LICENSE).

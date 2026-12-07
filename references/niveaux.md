# Niveaux de moyens : chemin par mode

Principe : le chemin N0 fonctionne seul. Chaque niveau ajoute des données, jamais de nouvelles règles. Un chiffre d'outil tiers est marqué ESTIMATION OUTIL (nom, date).

## Ce que chaque niveau apporte

| Niveau | Données réelles accessibles | Limite principale |
|---|---|---|
| N0 | Pages publiques, robots.txt, sitemap, SERP observée, autocomplétion, "Autres questions posées", données fournies par l'utilisateur (exports) | Pas de données de compte, une page à la fois |
| N1 | Tout N0 + écrans des comptes de l'utilisateur : Search Console, Bing Webmaster Tools, Keyword Planner, Business Profile, Merchant Center, PageSpeed Insights, test des résultats enrichis, versions gratuites d'outils SEO | Un écran à la fois, quotas des versions gratuites |
| N2 | Tout N1 + scripts du skill (`scripts/` : crawl, faits de page, PageSpeed API, comparaison, analyse d'export) et API gratuites | Réseau sortant nécessaire (sauf analyse d'export) ; API Search Console par MCP maison, non fournie |
| N3 | Tout N2 + bases tierces : volumes, difficulté, mots-clés et backlinks des concurrents, crawl avec rendu JavaScript | Payant, estimations d'outil |

## Matrice mode × niveau

| Mode | N0 | N1 (navigateur) | N2 (API gratuites) | N3 (payant) |
|---|---|---|---|---|
| Brief | SERP, questions, entités, sources primaires | + requêtes et pages existantes dans Search Console | + export complet des requêtes | + volumes et lacunes concurrentes |
| Mots-clés | Autocomplétion, "Autres questions", Trends, recoupement de SERP | + Search Console, Keyword Planner, recherche de mots-clés Bing | + historique Search Console complet | + volumes, difficulté, mots-clés concurrents |
| Audit | Lecture HTML de la page, robots.txt | + inspection d'URL, PageSpeed, test des résultats enrichis | + lot d'URLs | + crawl complet |
| Technique | robots.txt, sitemap, HTML source, en-têtes visibles | + inspection d'URL, rapports d'indexation, Core Web Vitals | + crawl par script, API PageSpeed sur lot | + crawl avec rendu JavaScript |
| Migration | Plan, mapping depuis sitemap et pages connues | + exports Search Console (pages, liens), outil de changement d'adresse (lecture) | + photo avant / après par script | + crawl comparatif complet |
| Local | Fiche publique, cohérence nom-adresse-téléphone visible | + Business Profile (lecture), avis | + exports | + suivi de position géolocalisé |
| E-commerce | Fiche produit, balisage, facettes observées | + Merchant Center (lecture), rapport fiches marchand | + lot de fiches | + crawl des facettes |
| Média | Article, images, balises | + rapport Discover, actualités dans Search Console | + exports | + suivi concurrent |
| GEO | Accès robots, extractibilité, test manuel de requêtes | + rapports IA de Search Console et Bing | + exports | + outils de suivi de citations (ESTIMATION OUTIL) |
| International | hreflang visible, SERP du marché | + Search Console filtré par pays | + exports par pays | + volumes par pays |
| Mesure | Plan de mesure, indicateurs | + lecture des rapports | + tableau de bord automatisé | + données concurrentes |

## Règles du niveau N1 (navigateur)

| Règle | Détail |
|---|---|
| Lecture seule | Aucune soumission, aucun réglage, aucune suppression sans demande explicite |
| Session de l'utilisateur | Utiliser les comptes déjà ouverts ; ne jamais saisir d'identifiants à sa place |
| Ponctuel | Relever ce qui sert le livrable, pas d'extraction massive |
| Conditions d'utilisation | Respecter celles de chaque outil ; en cas de doute, demander à l'utilisateur un export |
| Traçabilité | Noter l'écran lu, la période et la date de lecture |
| Portabilité | Hors Claude, remplacer par le navigateur de l'agent ou par un export fourni par l'utilisateur |

## Règles du niveau N3 (payant)

- Annoncer le coût estimé avant chaque appel et attendre l'accord.
- Marquer chaque chiffre ESTIMATION OUTIL (nom, date).
- Ne jamais présenter une difficulté ou un trafic estimé comme un fait.
- Si deux outils divergent, afficher les deux valeurs.

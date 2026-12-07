# Changelog

## v2.2 (renommage) : 2026-12-07

- Le skill « SEO & Co » (seo-and-co) devient « Icare » (icare). Aucun changement de méthode.

## v2.2 : 2026-12-01

Outillage.
- Bloc N1 : `parcours-navigateur.md` (extraction DOM en lecture seule, fiches de lecture par outil, exports acceptés).
- Bloc N2 : `scripts/` (gsc_export, page_facts, crawl, psi, compare) et nouveau mode Données (`modes/donnees.md`).
- Bloc N3 : `n3-adaptateurs.md` (coût annoncé, champs, marquage ESTIMATION OUTIL, divergences).
- Non inclus : MCP maison pour l'API Search Console (OAuth) ; test des scripts sur un site réel.

## v2.1 : 2026-12-01

Corrections issues du banc d'essai à l'aveugle (4 cas : v2 40,0 ; claude-seo 36,2 ; v1 36,1 sur 50).
- G-46 pagination (S-G26) ; ajout dans les modes E-commerce et Technique.
- B-25 nouveaux contrôles IA de Bing et calendrier 2027 (via relais S-R3).
- Sources préférées réservées aux sites de contenu et d'actualité.
- Audit : tableaux de 5 colonnes au plus, plan d'action en liste, bloc de recommandations éditoriales obligatoire.
- Format de sortie : tableaux de 5 colonnes au plus ; URL officielle de chaque source en fin de livrable ; détail non relevé = N/V.

Résultat à l'aveugle (même évaluateur, 4 cas) : v2.1 39,6 / v2.0 34,3 sur 50.

## v2.0 : 2026-12-01

Skill adaptatif aux moyens et aux typologies.
- Étape 0 : typologie + niveau de moyens (N0 rien, N1 navigateur, N2 API gratuites, N3 payant). Nouveaux fichiers `niveaux.md` et `outils.md`.
- Nouveau niveau de preuve : ESTIMATION OUTIL (nom, date).
- Nouveaux modes : Mots-clés, Migration, Local, E-commerce, Média, Mesure.
- Nouvelles règles G-36 à G-45 (FAQ, sources préférées, contenu IA, migration, facettes, produits, Discover, local) ; sources S-G18 à S-G25, relais S-R1 et S-R2.
- Audit : notation 1 / 0,5 / 0, dépendances entre correctifs, contrôle d'échec, blocs par typologie.
- Brief : variantes créer / améliorer, règle de pertinence de la marque.
- Fiche marché fr-FR.
- Règles communes 9 à 12 : navigateur en lecture seule, coût annoncé, contrôle d'échec, interdits de méthode.
- Banc d'essai : `evals/` (12 cas, grille de notation).

Limites connues :
- G-36 et G-38 via relais : texte officiel à relire en veille.
- G-43 et G-45 lus par extraits.
- Quotas des outils gratuits non vérifiés.
- Scripts N2 et MCP : prévus au bloc 4, non inclus.

## v1.0 : 2026-11-03

Création du skill. 28 sources au registre, plus 6 sources de veille.

Corrections faites pendant la vérification avant livraison :
- Anthropic publie désormais ses plages IP (`claude.com/crawling/bots.json`, page mise à jour le 2026-04-07) : I-03 corrigée.
- OAI-SearchBot : retrait de la mention "pas d'entraînement", absente de la version actuelle de la page OpenAI ; ajout du crawl partagé possible entre OAI-SearchBot et GPTBot.
- Contrôle "Search generative AI" de Search Console : disponible pour tous les sites depuis le 31/08/2026, inclus par défaut (G-14, G-35). Une version antérieure le décrivait comme limité au Royaume-Uni d'après une source secondaire.
- Bing : ajout de hreflang et des règles sur les versions localisées (B-21, B-22, blog Bing du 2025-12-19).
- Bing : séparation des règles lues sur la page officielle et des règles connues via relais (B-19, B-20, B-24).
- RFC 9309 : formulation corrigée (au-delà de 5 redirections, le robot "peut" considérer le fichier indisponible).
- Mode Audit : comptage précisé après le test (partiel = 0, N/V et N/A exclus de la note).
- Ajout des règles Google sur titres, extraits, Starter Guide, Core Web Vitals, données structurées, core updates et canonicalisation (G-26 à G-34).

Limites connues :
- Sections 1 à 5 et "Abus" des Bing Webmaster Guidelines non lues en texte intégral (rendu JavaScript).
- Texte intégral des Search Quality Rater Guidelines non relu.
- Langue des réponses des assistants IA : non documentée par les fournisseurs.

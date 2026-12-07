# Règles Bing et Copilot

Vérifiées le 2026-11-03. La page officielle des guidelines (S-B1) s'affiche en JavaScript : sections 6 à 21 lues dans un navigateur, sections 1 à 5 lues via l'extrait indexé de la page officielle. Les règles marquées "via relais" figurent dans la doc officielle d'après un média qui la cite (S-B3) : texte officiel non relu directement, à reconfirmer en veille.

| ID | Règle (reformulée) | Source | Vérifié le | Preuve |
|---|---|---|---|---|
| B-01 | Les guidelines couvrent Bing, Copilot et les résultats de l'API de grounding. Les suivre rend éligible à l'indexation, au classement et aux citations, sans garantie. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-02 | Fraîcheur : `lastmod` exact dans le sitemap, en-têtes de validation (ETag), notification IndexNow à chaque ajout, mise à jour ou suppression. | S-B1, S-B2 | 2026-11-03 | DOCUMENTÉ |
| B-03 | Contenu dupliqué sur plusieurs URLs : dilue les signaux et réduit la sélection pour le grounding. Consolider via canonical, contrôle des paramètres, structure d'URL stable. Le canonical ne remplace pas la correction du problème. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-04 | Déménagement : 301 pour un changement permanent, 302 seulement pour moins de 2 jours, redirection plutôt que canonical. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-05 | Rendu : ne pas cacher le contenu critique derrière le rendu côté client, éviter les requêtes superflues et les URLs à paramètres en masse, ne pas bloquer Bingbot. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-06 | Suppression : renvoyer un 404, utiliser les outils de suppression Bing si utile, notifier via IndexNow. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-07 | Directives : robots.txt contrôle le crawl, pas l'indexation. `NOINDEX` exclut de Bing, Copilot et grounding. `NOSNIPPET` et `data-nosnippet` limitent l'affichage et la qualité de citation. `data-snippet` délimite le texte affichable ou citable. `NOARCHIVE` exclut des réponses Copilot et du grounding. `NOCACHE` limite Copilot à l'URL, au titre et à l'extrait. Transition prévue en 2027, voir B-25. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-08 | Contenu : satisfaire pleinement l'intention, original, compréhensible sans contexte externe. Pages minces, saturées de publicité ou uniquement affiliées perdent en éligibilité. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-09 | Abus : manipuler les liens entrants pour gonfler l'autorité est contraire aux guidelines. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-10 | Images et vidéos : en appui du texte, jamais seule source d'information. Noms de fichiers descriptifs, alt, légendes, transcriptions. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-11 | HTML : `<title>` et meta description présents, uniques et pas trop courts ; hiérarchie H1 à H6 logique ; HTML sémantique. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-12 | Données structurées : peuvent aider le grounding, sans garantie ; doivent refléter le contenu visible. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-13 | Vérifiabilité : faits et définitions explicites, affirmations clés non implicites, information importante visible sur l'URL elle-même. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-14 | Entités : nommer personnes, organisations, produits et lieux de façon claire et constante. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-15 | Un sujet principal par URL ; titres, intertitres et intention alignés. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-16 | Information essentielle en haut de page, pas de longue introduction. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-17 | Mettre à jour quand les faits changent, retirer l'obsolète, utiliser les signaux de fraîcheur de façon appropriée. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-18 | Stabilité d'URL et efficacité du crawl : Bing alloue le crawl selon santé, efficacité, qualité des signaux et valeur. | S-B1 | 2026-11-03 | DOCUMENTÉ |
| B-19 | Abus liés à l'IA : "Keyword Stuffing and Artificially Engineered Language" (y compris contenu conçu pour déclencher des citations), prompt injection et manipulation des modèles, contenu généré à grande échelle sans supervision éditoriale (peut être exclu de l'index). | S-B3 | 2026-11-03 | DOCUMENTÉ via relais |
| B-20 | Le GEO est nommé dans les guidelines : éligibilité au grounding et aux citations, sans garantie. Une baisse de clics ne signifie pas forcément une baisse de visibilité (citations Copilot). | S-B3 | 2026-11-03 | DOCUMENTÉ via relais |
| B-21 | International : utiliser hreflang pour indiquer langue et région ciblées. Les versions localisées doivent réellement différer (terminologie, exemples, réglementation, prix). Pas plusieurs pages dans la même langue pour le même objectif. | S-B4 | 2026-11-03 | DOCUMENTÉ |
| B-22 | Doublons et IA : les LLM qui s'appuient sur l'index Bing regroupent les URLs quasi identiques et en retiennent une, parfois la mauvaise. Le doublon n'est pas pénalisé mais réduit la visibilité et retarde la prise en compte des mises à jour. | S-B4 | 2026-11-03 | DOCUMENTÉ |
| B-23 | Mesure : Bing Webmaster Tools propose des rapports SEO/GEO (erreurs agrégées sur le site). | S-B5 | 2026-11-03 | DOCUMENTÉ |
| B-24 | Mesure : Bing Webmaster Tools propose un tableau de bord de performance IA (citations). | S-B3 | 2026-11-03 | DOCUMENTÉ via relais |

## Non relu dans ce cycle

- Sections 1 à 5 et section "Abus" de la page officielle en texte intégral (rendu JavaScript partiel).
- Attributs `lang` et en-tête `Content-Language` côté Bing : non documentés dans les pages lues.
| B-25 | Nouveaux contrôles IA (annonce du 30/10/2026) : préférences séparées "AI Training" (robots.txt) et "AI Grounding" (par page), sans effet sur l'éligibilité aux résultats Bing. Calendrier : préférences temporaires dans Bing WMT le 15/12/2026 pour les sites utilisant NOARCHIVE ou NOCACHE ; nouvelles préférences appliquées au crawl dès le 01/02/2027 ; NOARCHIVE et NOCACHE ne valent plus préférences IA à partir du 01/03/2027. Jusque-là, B-07 s'applique. | S-R3 | 2026-12-01 | DOCUMENTÉ via relais |

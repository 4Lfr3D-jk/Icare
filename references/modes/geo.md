# Mode GEO

## Principe
Selon Google, optimiser pour la recherche IA reste du SEO (G-10, G-11). Bing nomme le GEO et ajoute des consignes de grounding (B-13 à B-16, B-20). Les assistants (OpenAI, Anthropic, Perplexity) ne documentent que l'accès et la mesure (ia-search.md) ; aucun ne publie de critères de sélection des sources (I-10).

## Checklist

| # | Contrôle | Règles |
|---|---|---|
| 1 | Accès : Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot, PerplexityBot autorisés (robots.txt, CDN, WAF) | G-18, B-05, I-01, I-04 |
| 2 | Éligibilité Google : page indexée avec extrait ; site non exclu via le contrôle "Search generative AI" de Search Console | G-10, G-14, G-35 |
| 3 | Directives : aucune `nosnippet`, `NOARCHIVE`, `NOCACHE` involontaire ; si NOARCHIVE ou NOCACHE est présent, prévoir la transition Bing (dates B-25) | G-16, B-07, B-25 |
| 4 | Extractibilité : un sujet par URL, info clé en haut, faits explicites, entités constantes | B-13 à B-16 |
| 5 | Valeur : contenu non-commodity, expérience ou donnée propre | G-13 |
| 6 | Fraîcheur : mise à jour réelle, `lastmod`, IndexNow | B-02, B-17, G-04 |
| 7 | Mesure : Search Console (rapport IA générative), Bing WMT (performance IA), `utm_source=chatgpt.com` dans l'analytics ; protocole manuel de relevé (`modes/mesure.md`) | G-15, B-23, B-24, I-06 |
| 8 | Sources préférées (Google), seulement pour les sites de contenu et d'actualité suivis par leurs lecteurs : site inclus dans le contrôle "Search generative AI" ; inviter l'audience à choisir le site. Ne pas le recommander à une page d'accueil commerciale | G-37 |

## Contradictions et écarts entre moteurs

| Sujet | Google | Bing | Assistants IA | Conduite du skill |
|---|---|---|---|---|
| Découpage du contenu | Pas nécessaire (G-11) | Un sujet par URL, info clé en haut (B-15, B-16) | Non documenté | Structure claire pour le lecteur, sans fragmenter en pages |
| Directives d'exclusion IA | nosnippet, max-snippet, noindex ; Google-Extended hors Search (G-16) | NOARCHIVE, NOCACHE, data-snippet (B-07) ; remplacés en 2027 par AI Training / AI Grounding (B-25) | Jetons robots.txt par usage (I-01) | Traiter chaque moteur séparément |
| Données structurées | Non requises pour l'IA (G-17) ; FAQ sans affichage enrichi (G-36) | Peuvent aider, sans garantie (B-12) | Non documenté | Utiles si fidèles au visible, jamais présentées comme levier GEO |
| llms.txt | Ignoré (G-11) | Non mentionné dans les sections lues | Non documenté (I-09) | Facultatif, aucun gain annoncé |
| Respect de robots.txt | Robots communs de Google : toujours en crawl automatique (S-G6) | robots.txt contrôle le crawl, pas l'indexation (B-07) | Robots "user" (ChatGPT-User, Perplexity-User) peuvent l'ignorer (ia-search.md) | Signaler la limite au client |
| Versions localisées proches | hreflang + canonical vers une version préférée de même langue (G-24, G-34) | hreflang + versions réellement différenciées ; les LLM regroupent les quasi-doublons (B-21, B-22) | Non documenté | Différencier réellement chaque marché, sinon consolider |
| Exclusion des fonctions IA | Contrôle "Search generative AI" dans Search Console (G-35) | NOARCHIVE (B-07) | Jeton de recherche dans robots.txt (I-01) | Décision de la marque, réglée moteur par moteur |

## Refus
Contenu conçu pour déclencher des citations, mentions artificielles, prompt injection, pages par requête fan-out (B-19, G-11, G-12).

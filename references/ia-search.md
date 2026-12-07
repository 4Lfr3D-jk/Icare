# Règles assistants et moteurs IA

Vérifiées le 2026-11-03.

## Crawlers : qui fait quoi

| Opérateur | User-agent | Rôle | Si bloqué | Source |
|---|---|---|---|---|
| OpenAI | OAI-SearchBot | Affiche les sites dans ChatGPT search. Si GPTBot est aussi autorisé, OpenAI peut utiliser un seul crawl pour les deux usages | Exclu des réponses de recherche, lien de navigation possible | S-I1 |
| OpenAI | GPTBot | Entraînement des modèles | Signale le refus d'entraînement, sans effet documenté sur la recherche | S-I1 |
| OpenAI | ChatGPT-User | Visite déclenchée par un utilisateur | robots.txt peut ne pas s'appliquer ; ne décide pas de l'affichage en recherche | S-I1 |
| OpenAI | OAI-AdsBot | Vérifie les pages d'annonces | Concerne uniquement les annonces | S-I1 |
| Anthropic | ClaudeBot | Collecte pour l'entraînement | Contenu futur exclu de l'entraînement | S-I3 |
| Anthropic | Claude-SearchBot | Indexation pour la recherche | Visibilité réduite dans les réponses de recherche | S-I3 |
| Anthropic | Claude-User | Récupération sur demande d'un utilisateur | Le contenu ne peut plus être récupéré pour une question | S-I3 |
| Perplexity | PerplexityBot | Affiche et lie les sites dans Perplexity, pas d'entraînement | Exclu des résultats | S-I4 |
| Perplexity | Perplexity-User | Visite sur demande d'un utilisateur, lien vers la page dans la réponse | Ignore généralement robots.txt ; filtrage possible au niveau WAF | S-I4 |
| Google | Google-Extended | Jeton de contrôle : entraînement Gemini et grounding (Gemini Apps, Vertex) | Aucun effet sur Google Search | S-G6 |
| Microsoft | Bingbot | Index de Bing, base de Copilot | Exclu de Bing et du grounding | S-B1 |

## Règles

| ID | Règle (reformulée) | Source | Vérifié le | Preuve |
|---|---|---|---|---|
| I-01 | Chaque jeton se règle indépendamment : on peut autoriser la recherche et refuser l'entraînement. | S-I1, S-I3, S-I4 | 2026-11-03 | DOCUMENTÉ |
| I-02 | Délai de prise en compte d'un changement robots.txt : environ 24 h (OpenAI, Perplexity). | S-I1, S-I4 | 2026-11-03 | DOCUMENTÉ |
| I-03 | Vérification d'authenticité : plages IP publiées par OpenAI (`openai.com/searchbot.json`, `gptbot.json`, `chatgpt-user.json`), Perplexity (`perplexity.ai/perplexitybot.json`, `perplexity-user.json`) et Anthropic (`claude.com/crawling/bots.json`). | S-I1, S-I4, S-I3 | 2026-11-03 | DOCUMENTÉ |
| I-04 | Pare-feu et CDN : peuvent bloquer les robots même si robots.txt les autorise. Perplexity documente des règles WAF ; Google cite le blocage CDN. | S-I4, S-G4 | 2026-11-03 | DOCUMENTÉ |
| I-05 | ChatGPT search : tout site public peut apparaître ; ne pas bloquer OAI-SearchBot. Pour exclure totalement : `noindex`, avec crawl autorisé pour que la balise soit lue. | S-I2 | 2026-11-03 | DOCUMENTÉ |
| I-06 | Mesure ChatGPT : `utm_source=chatgpt.com` ajouté aux liens de référence. | S-I2 | 2026-11-03 | DOCUMENTÉ |
| I-07 | Agents navigateurs (Atlas) : s'appuient sur les attributs ARIA ; suivre WAI-ARIA sur boutons, menus et formulaires. | S-I2 | 2026-11-03 | DOCUMENTÉ |
| I-08 | Anthropic respecte robots.txt, l'extension non standard Crawl-delay et ne contourne pas les CAPTCHA. Bloquer par IP n'est pas une exclusion fiable car le robot ne peut plus lire robots.txt. Règle à poser sur chaque sous-domaine. | S-I3 | 2026-11-03 | DOCUMENTÉ |
| I-09 | llms.txt : aucune doc lue d'OpenAI, Anthropic, Perplexity ou Bing n'indique son usage pour sélectionner ou citer un site. Ne lui attribuer aucun effet (pour Google, voir G-11). | S-I1 à S-I4, S-B1 | 2026-11-03 | HYPOTHÈSE (absence de documentation) |
| I-10 | Aucun fournisseur lu ne publie de critères de sélection des sources citées au-delà de l'accès. Toute "technique de citation" spécifique doit être traitée au mieux comme une observation d'étude, à sourcer. | S-I1 à S-I4 | 2026-11-03 | HYPOTHÈSE (absence de documentation) |

## Non trouvé dans les docs lues

- Langue des réponses et des sources citées (OpenAI, Anthropic, Perplexity) : aucune règle publique trouvée. Tester par marché (voir `modes/international.md`).
- Fournisseurs de recherche tiers utilisés par ChatGPT : non nommés dans les pages lues.

# Mode Technique

Méthode par niveau de moyens : `references/niveaux.md`. N0 = lecture des pages publiques ; N1 = mêmes contrôles dans les outils officiels via le navigateur ; N2 = en lot par script ou API ; N3 = crawl complet.

| Contrôle | Méthode gratuite | Règles |
|---|---|---|
| Statut HTTP et indexation | Inspection d'URL (Search Console), Site Explorer (Bing Webmaster Tools) | G-01 |
| robots.txt | Lire `/robots.txt`. Selon RFC 9309 : si le fichier est injoignable pour erreur serveur ou réseau, le robot doit supposer une interdiction totale ; au-delà de 5 redirections consécutives, il peut considérer le fichier indisponible ; les règles ne sont pas une autorisation d'accès. | S-S1 |
| Désindexation | `noindex` + crawl autorisé (pas de Disallow) | G-02, B-07 |
| Robots IA | Vérifier chaque jeton du tableau de `ia-search.md`, puis les règles CDN et WAF, puis les logs serveur. Prévoir environ 24 h avant prise en compte d'un changement. | I-01, I-02, I-04 |
| Authenticité des robots | Comparer les IP aux fichiers publiés : OpenAI, Perplexity, Anthropic (I-03), Google (`googlebot.json`, S-G6) | I-03 |
| Canonical et doublons | Inspection d'URL : canonical choisi par Google vs déclaré ; un seul canonical cohérent par page, défini dans le HTML source | G-26, G-34, B-03 |
| Redirections | 301 pour les changements permanents ; côté Bing, 302 seulement pour moins de 2 jours ; redirection plutôt que canonical pour un déménagement | G-34, B-04 |
| Sitemap | `lastmod` exact, soumis dans Search Console et Bing Webmaster Tools | B-02 |
| IndexNow | Clé de 8 à 128 caractères dans un fichier texte UTF-8 à la racine ; notifier chaque ajout, modification ou suppression ; jusqu'à 10 000 URLs par requête POST ; un 200 ne garantit pas l'indexation | B-02, B-06, S-B2 |
| Rendu JavaScript | Comparer HTML source et HTML rendu (Inspection d'URL) | G-18, B-05 |
| Title et méta | Uniques par page, descriptifs, langue du contenu | G-27, G-28, B-11 |
| Expérience de page | PageSpeed Insights, rapport Core Web Vitals : LCP ≤ 2,5 s, INP < 200 ms, CLS < 0,1 | G-31 |
| Accessibilité agents | Rôles et libellés ARIA sur boutons, menus, formulaires | I-07 |
| Données structurées | Test des résultats enrichis ; JSON-LD ; contenu identique au visible ; types les plus spécifiques ; FAQPage sans affichage enrichi Google | G-17, G-32, G-36, B-12 |
| Pagination | Canonical propre à chaque page paginée, liens crawlables, pas de `#` | G-46 |
| URLs à paramètres et facettes | Lister les paramètres, décider indexation ou blocage | G-42, B-05 |
| Migration | Voir `modes/migration.md` | G-39 à G-41 |

## Exemple robots.txt "recherche oui, entraînement non" (à adapter)

```
User-agent: OAI-SearchBot
Allow: /

User-agent: GPTBot
Disallow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: Claude-User
Allow: /

User-agent: ClaudeBot
Disallow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Disallow: /
```

Effets documentés : I-01, G-16 (Google-Extended sans effet sur Search). Accepter ou refuser l'entraînement est une décision de la marque, pas une recommandation SEO. Les robots déclenchés par un utilisateur (ChatGPT-User, Perplexity-User) peuvent ne pas appliquer robots.txt (ia-search.md).

## Outillage
- N1 : extraction DOM et fiches de lecture, `parcours-navigateur.md`.
- N2 : `scripts/page_facts.py` (page + robots IA), `scripts/crawl.py` (site), `scripts/psi.py` (Core Web Vitals). Voir `modes/donnees.md`.

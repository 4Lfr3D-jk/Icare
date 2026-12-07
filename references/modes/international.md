# Mode International

Marchés anglophones et hispanophones, extensible. Spécificités par marché : `references/marches/`.

## Étapes

| # | Étape | Méthode | Règles |
|---|---|---|---|
| 1 | Choisir la variante | Un code hreflang valide par marché : anglais `en-US`, `en-GB`, `en-AU`, `en-CA` ; espagnol `es-ES`, `es-MX`, `es-AR`, `es-CO`, `es-US`. Pas `es-419`, pas `en-UK`. Un code de langue seul (`es`, `en`) peut servir de version générique. Fiche marché existante dans `marches/`, sinon la créer depuis `_modele.md`. | G-19, G-20 |
| 2 | Structure d'URL | Sous-dossier par défaut (simple, même hébergement) ; ccTLD si ciblage d'un seul pays et budget ; pas de paramètres d'URL. | G-23 |
| 3 | Recherche native | Requêtes trouvées dans la langue du marché : Search Console filtré par pays, Google Trends par pays, autocomplétion et "Autres questions posées" avec langue et pays paramétrés. Jamais de mots-clés traduits. | Méthode du skill (HYPOTHÈSE d'efficacité) ; G-03 pour la finalité |
| 4 | SERP et IA du marché | Observer la SERP et les réponses IA avec langue et pays du marché, sans personnalisation ; comparer au marché d'origine. Noter ce qui ne peut pas être simulé (localisation fine, compte connecté). | ia-search.md (langue des réponses non documentée) |
| 5 | Localisation | Adapter terminologie, exemples, réglementation, prix, devise, unités, dates, registre. Les versions doivent réellement différer. Relecture par un natif. | B-21, G-08 |
| 6 | Langue unique | Une seule langue par page ; title dans la langue du contenu. | G-21, G-27 |
| 7 | Hreflang | Une méthode (HTML, en-tête ou sitemap), liens réciproques, auto-référence, URLs absolues, `x-default`. Relier en priorité chaque nouvelle version au marché d'origine. | G-19, B-21 |
| 8 | Doublons régionaux | Contenu quasi identique (ex. `en-US` / `en-GB`) : différencier ou consolider. Canonical dans la même langue que la page, jamais vers une autre langue. | G-24, G-34, B-22 |
| 9 | Pas de redirection automatique | Sélecteur de langue visible ; aucune redirection par IP ou réglage navigateur. | G-22 |

## Moteurs dominants par marché
À établir à chaque mission depuis une source publique datée, citée avec sa date. Ne jamais supposer.

## Livrable : fiche marché

| Champ | Contenu |
|---|---|
| Variante et code hreflang | |
| Intention dominante observée | |
| Requêtes de départ (langue native) | |
| Concurrents visibles (SERP du marché) | |
| Structure d'URL retenue | |
| Points légaux et culturels | à valider par un natif |
| Ce qui n'a pas pu être vérifié | |

Puis brief localisé (mode Brief), rédigé dans la langue du marché.

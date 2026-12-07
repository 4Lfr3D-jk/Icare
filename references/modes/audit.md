# Mode Audit

Note sur 20, en 4 blocs de 5 points. Chaque point cite sa règle. Un critère rempli vaut 1, partiel 0,5, non rempli 0. Un critère non vérifiable (accès manquant) est marqué "N/V" ; un critère sans objet est marqué "N/A". Les deux sont exclus de la note, qui s'exprime alors sur le nombre de critères évalués (ex. 9,5/13). Le niveau de moyens (N0 à N3, `references/niveaux.md`) est indiqué en tête : il explique la plupart des N/V.

Si une typologie est connue, ajouter le bloc correspondant (hors note sur 20, noté à part) : Local (`modes/local.md`), E-commerce (`modes/ecommerce.md`), Média (`modes/media.md`).

| Bloc | Critère (1 pt chacun) | Règle |
|---|---|---|
| A. Éligibilité technique | Statut 200 et indexable | G-01 |
| | Pas de blocage robots.txt, CDN ou WAF pour Googlebot, Bingbot et les robots de recherche IA voulus | G-18, B-05, I-04 |
| | Contenu principal présent en HTML texte (pas uniquement en rendu client ou en image) | G-18, B-05 |
| | Canonical cohérent, pas de doublon | G-26, G-34, B-03 |
| | Aucune directive qui limite involontairement l'usage IA (`nosnippet`, `NOARCHIVE`, `NOCACHE`) | G-16, B-07 |
| B. Qualité et confiance | Apport original au-delà du top 10, intention pleinement satisfaite | G-03, G-13, B-08 |
| | Auteur réel identifié, page auteur | G-05 |
| | Sources primaires citées pour chaque chiffre | G-03, B-13 |
| | Pas d'erreur factuelle facile à vérifier, infos à jour | G-03, B-17 |
| | Date de mise à jour honnête | G-04 |
| C. Structure et extractibilité | Un sujet principal, titre et H2 alignés | B-15 |
| | Information clé en haut de page | B-16 |
| | Faits explicites, compréhensibles sans contexte externe | B-13 |
| | Entités nommées de façon constante | B-14 |
| | Title et méta uniques, descriptifs, hiérarchie Hn logique | G-27, G-28, B-11 |
| D. Conformité et risques | Aucun signal de spam (stuffing, texte caché, doorway) | G-09, B-09, B-19 |
| | Pas de page dupliquant une autre intention du site | G-12, B-03 |
| | Données structurées fidèles au contenu visible ; pas de FAQPage ou HowTo recommandé pour un affichage Google | G-17, G-32, G-36, B-12 |
| | Médias avec alt et légende | G-30, B-10 |
| | Maillage interne entrant et sortant | G-18 |

## Sortie
1. Niveau de moyens utilisé. Note sur les critères évalués et note par bloc.
2. Tableau des constats, 5 colonnes au plus : critère, constat (avec preuve), correctif, règle, priorité (haute si bloc A).
3. Plan d'action en liste numérotée, dans l'ordre d'exécution : pour chaque correctif important, dépendance éventuelle, contrôle d'échec et indicateur à suivre (`modes/mesure.md`).
4. Recommandations éditoriales (obligatoire pour une page de contenu ou une page d'accueil) : angle non-commodity à renforcer, questions du lecteur non couvertes, entités à nommer, sections à ajouter ou retirer (G-03, G-13, B-13, B-14). Concrètes et propres à la marque, pas génériques.
5. Points N/V et niveau de moyens qui permettrait de les vérifier.
Ne jamais présenter la note comme une prédiction de classement (G-01).

## Outillage
Faits de la page : extraction DOM (`parcours-navigateur.md`) ou `scripts/page_facts.py`. Données de performance : export Search Console analysé avec `scripts/gsc_export.py`.

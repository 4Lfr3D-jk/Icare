# Mode Veille (mise à jour du skill)

À lancer à la demande ou en tâche planifiée mensuelle. Le mode propose des changements, il ne les applique jamais seul.

## Procédure

| # | Étape | Détail |
|---|---|---|
| 1 | Lire la date de dernière vérification | `sources-registry.md`, en tête de fichier |
| 2 | Relire les sources de veille | Mises à jour de la doc Google, blog Search Central, tableau de statut Google, flux du blog Bing Webmaster, flux de la page crawlers OpenAI (URLs dans le registre) |
| 3 | Relire chaque source du registre | Relever la date "MAJ page" ; si elle a changé, relire le contenu et comparer aux règles qui en dépendent |
| 4 | Relire les règles "via relais" et "non relu" | Tenter la lecture de la page officielle (navigateur si rendu JavaScript) ; si confirmé, passer en DOCUMENTÉ |
| 4b | Revérifier `outils.md` | Existence, fonctions et quotas des outils gratuits et payants ; mettre à jour la date |
| 5 | Vérifier l'existence des URLs | URL morte ou redirigée : le signaler, chercher la nouvelle page officielle, ne rien supposer |
| 6 | Produire le diff | Tableau ci-dessous, une ligne par règle touchée |
| 7 | Attendre la validation | Ne modifier aucun fichier sans accord explicite |
| 8 | Appliquer après accord | Modifier la règle, mettre à jour le registre (dates, lecture), ajouter une entrée dans `changelog.md` |

## Format du diff

| Règle | Ancienne formulation | Nouvelle formulation proposée | Source (URL, MAJ page) | Preuve | Impact sur les modes |
|---|---|---|---|---|---|

Cas particuliers :
- Nouvelle règle : ID suivant disponible dans le fichier du moteur, jamais de réutilisation d'un ID supprimé.
- Règle retirée par la source : proposer sa suppression et lister les fichiers de modes qui la citent.
- Contradiction nouvelle entre moteurs : proposer une ligne dans le tableau de `modes/geo.md`.

## Résumé à livrer
TL;DR en 5 puces maximum : ce qui a changé, règles touchées, ce qui reste à vérifier.

## Exemple de consigne pour une tâche planifiée mensuelle
"Charge le skill icare et exécute le mode Veille. Produis le diff et le résumé. N'applique aucune modification."

## Journal des mises à jour Google observées (contexte, pas des règles)

| Date | Événement | Source | Effet sur le skill |
|---|---|---|---|
| 2026-05-07 | Fin des résultats enrichis FAQ | S-R1 | G-36 |
| 2026-05-27 | Sources préférées dans AI Mode et AI Overviews | S-G19 | G-37 |
| 2026-09-24 au 2026-10-08 | Spam update de septembre 2026 (mondiale, toutes langues) | Tableau de statut Google (via relais) | Aucune règle nouvelle ; en cas de baisse, revoir les politiques anti-spam (G-08, G-09) |
| 2026-10-01 | Guide sur le contenu IA : relecture manuelle | S-R2 | G-38 |
| 2026-10-30 | Bing : contrôles AI Training / AI Grounding, fin de NOARCHIVE et NOCACHE comme préférences IA au 01/03/2027 | S-R3 | B-25 |

## À vérifier au prochain cycle (signalé par le banc d'essai du 2026-12-01)

- B-04 : la limite "302 moins de 2 jours" figure-t-elle bien dans le texte officiel des Bing Webmaster Guidelines (et pas seulement dans une déclaration publique) ? Sinon, la passer en OBSERVÉ.
- Rapport hreflang de Search Console : confirmer son retrait et le contrôle de remplacement (inspection d'URL, crawl).

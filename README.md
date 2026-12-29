# Veille Culticlair

Ce dossier publie la liste des aides et des droits que l'appli Culticlair montre aux agriculteurs dans « Mes aides et
mes droits ». L'appli télécharge les deux fichiers ci-dessous (la même liste pour tout le monde) et trie sur le
téléphone : rien de la ferme n'est envoyé ici.

**Aucune donnée de ferme ici** : ni nom, ni SIRET, ni parcelle, ni traitement. Seulement des informations publiques,
tirées de pages officielles.

## Les fichiers

| Fichier | Ce qu'il contient | Qui le modifie |
|---|---|---|
| `aides.json` | Les aides ouvertes aux exploitations agricoles (toute la France : sites nationaux, régions, départements, agences de l'eau), avec leur page officielle | `publier.py`, chaque soir s'il y a du nouveau |
| `regles.json` | Les réductions MSA et crédits d'impôts que l'appli compare au profil de la ferme | à la main seulement, relu par le propriétaire |
| `journal.md` | Ce qui a changé à chaque passage du robot | le robot |
| `sources.md` | Les pages officielles que le robot lit | à la main (le propriétaire peut la corriger) |
| `robot.md` | La consigne du robot | à la main |
| `verifier.py` | Le vérificateur : un fichier refusé n'est jamais publié | à la main |
| `aides_ministere.py` | Ajoute la liste officielle « Aides publiques aux agriculteurs » du ministère de l'Agriculture (Aides Agri, data.gouv.fr, Licence Ouverte 2.0, chaque lundi) | à la main |
| `test_aides_ministere.py` | Ses tests : `python3 -I test_aides_ministere.py` | à la main |
| `test_verifier.py` | Les tests du vérificateur : `python3 -I test_verifier.py` | à la main |
| `controler.py` | Le contrôle de chaque jour : liste en ligne, pages officielles, prochaine version préparée ; ne publie rien | à la main |
| `publier.py` | Met en ligne cette version si tout est bon, relit la page, et revient en arrière si elle est abîmée (chaque soir, lancé par le Studio) | à la main |
| `test_publier.py` | Ses tests, sur un faux GitHub : `python3 -I test_publier.py` | à la main |
| `test_controler.py` | Ses tests : `python3 -I test_controler.py` | à la main |
| `.nojekyll` | Pour que GitHub Pages serve les fichiers tels quels | — |

## Vérifier avant de publier

```
python3 -I verifier.py aides.json [ancien_aides.json]
python3 -I verifier.py --regles regles.json
```

Code 0 : bon. Code 1 : refusé, avec la raison. Avec l'ancien fichier, une liste vide, ou qui perd plus de 15 % des
aides encore ouvertes, est refusée. Un lien vers un site absent de `sources.md` et de la liste officielle de
`verifier.py` est refusé aussi.

## La liste du ministère

```
python3 -I aides_ministere.py --essai   # montre ce qui changerait, n'écrit rien
python3 -I aides_ministere.py           # écrit aides.json et journal.md, ou refuse sans rien toucher
```

Nos aides ne changent pas ; celles du ministère ont un `id` en `aides-agri-…`, leur source et la date de la liste dans
le résumé. `sourceMinistere`, en tête de `aides.json`, donne la licence et la date ; l'appli ignore ce champ.

## Le contrôle de chaque jour

```
python3 -I controler.py resultat.json --proposition dossier   # contrôle, et prépare la prochaine version dans ce dossier
python3 -I controler.py resultat.json --erreurs-glissees      # prouve que des erreurs glissées exprès sont attrapées
```

Il dit « bon », « probleme » ou « pas-verifie ». Il ne publie rien. Pour publier une proposition : relire
`differences.md`, copier `aides.json` ici, puis `python3 -I verifier.py aides.json aides-avant.json`. Pour revenir en
arrière : remettre `aides-avant.json`, ou `git revert` du commit ; l'appli et le site acceptent une liste plus ancienne.

Il ne lit pas ce que disent les pages : un montant qui change sur une page officielle ne se voit qu'à la relecture. Les
sites qui refusent les robots sont écrits « n'a pas répondu » et comptés à part.

## Format

Le format (version 1) est celui que lit l'appli : `app/lib/aides/modeles_veille.dart` dans le dépôt Culticlair.

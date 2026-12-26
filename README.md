# Veille Culticlair

Ce dossier publie la liste des aides et des droits que l'appli Culticlair montre aux agriculteurs dans « Mes aides et
mes droits ». L'appli télécharge les deux fichiers ci-dessous (la même liste pour tout le monde) et trie sur le
téléphone : rien de la ferme n'est envoyé ici.

**Aucune donnée de ferme ici** : ni nom, ni SIRET, ni parcelle, ni traitement. Seulement des informations publiques,
tirées de pages officielles.

## Les fichiers

| Fichier | Ce qu'il contient | Qui le modifie |
|---|---|---|
| `aides.json` | Les aides ouvertes aux exploitations agricoles (toute la France : sites nationaux, régions, départements, agences de l'eau), avec leur page officielle | le robot, chaque semaine |
| `regles.json` | Les réductions MSA et crédits d'impôts que l'appli compare au profil de la ferme | à la main seulement, relu par Jean |
| `journal.md` | Ce qui a changé à chaque passage du robot | le robot |
| `sources.md` | Les pages officielles que le robot lit | à la main (Jean peut la corriger) |
| `robot.md` | La consigne du robot | à la main |
| `verifier.py` | Le vérificateur : un fichier refusé n'est jamais publié | à la main |
| `aides_ministere.py` | Ajoute la liste officielle « Aides publiques aux agriculteurs » du ministère de l'Agriculture (Aides Agri, data.gouv.fr, Licence Ouverte 2.0, chaque lundi) | à la main |
| `test_aides_ministere.py` | Ses tests : `python3 -I test_aides_ministere.py` | à la main |
| `test_verifier.py` | Les tests du vérificateur : `python3 -I test_verifier.py` | à la main |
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

## Format

Le format (version 1) est celui que lit l'appli : `app/lib/aides/modeles_veille.dart` dans le dépôt Culticlair.

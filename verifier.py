"""Vérificateur des fichiers de la veille Culticlair, avant toute publication.

    python3 -I verifier.py aides.json [ancien_aides.json]
    python3 -I verifier.py --regles regles.json

Code 0 : le fichier est bon. Code 1 : il ne doit pas être publié ; la raison est écrite en français.
Le format est celui que lit l'appli (app/lib/aides/modeles_veille.dart du dépôt Culticlair, version 1).
"""

import datetime
import json
import sys

VERSION = 1
THEMES = {"installation", "materiel", "bio", "eau", "haies", "energie", "batiments", "elevage", "formation", "autres"}
NIVEAUX = {"france", "region", "departement"}
ORGANISMES = {"MSA", "Impôts"}
CONDITIONS_ENTIERES = {"ageInstallationMax", "anneesDepuisInstallationMax"}
CONDITIONS_OUI_NON = {"bio", "entrepreneurIndividuel", "employeur", "activiteAgricole"}


def jour_valable(v):
    """Vrai si v est un jour qui existe, écrit AAAA-MM-JJ."""
    if not isinstance(v, str) or len(v) != 10:
        return False
    try:
        return datetime.date.fromisoformat(v).isoformat() == v
    except ValueError:
        return False


def texte(v):
    return isinstance(v, str) and v.strip() != ""


def lien(v):
    return texte(v) and v.startswith("https://") and len(v) > len("https://")


def _entete(donnees, cle):
    if not isinstance(donnees, dict):
        return ["le fichier n'est pas un objet JSON"], []
    erreurs = []
    if donnees.get("version") != VERSION:
        erreurs.append(f"version {donnees.get('version')!r} au lieu de {VERSION}")
    if not jour_valable(donnees.get("misAJourLe")):
        erreurs.append("misAJourLe n'est pas une date AAAA-MM-JJ")
    liste = donnees.get(cle)
    if not isinstance(liste, list):
        erreurs.append(f"pas de liste « {cle} »")
        liste = []
    return erreurs, liste


def _communs(e, nom, erreurs):
    """Champs communs aux aides et aux règles : textes, liens https, date de vérification."""
    for champ in ("id", "titre", "organisme", "resume"):
        if not texte(e.get(champ)):
            erreurs.append(f"{nom} : « {champ} » manque ou est vide")
    for champ in ("lien", "source"):
        if not lien(e.get(champ)):
            erreurs.append(f"{nom} : « {champ} » doit être une adresse https://")
    if not jour_valable(e.get("verifieLe")):
        erreurs.append(f"{nom} : « verifieLe » n'est pas une date AAAA-MM-JJ")


def _ids_uniques(liste, erreurs):
    vus = set()
    for e in liste:
        i = e.get("id") if isinstance(e, dict) else None
        if i in vus:
            erreurs.append(f"id en double : {i}")
        vus.add(i)


def verifier_aides(donnees, ancien=None):
    """Les raisons de refuser ce fichier d'aides (liste vide : il est bon). [ancien] : le fichier publié avant."""
    erreurs, liste = _entete(donnees, "aides")
    for n, a in enumerate(liste):
        nom = f"aide {n + 1}"
        if not isinstance(a, dict):
            erreurs.append(f"{nom} : ce n'est pas un objet")
            continue
        nom = f"aide {n + 1} ({a.get('id', '?')})"
        _communs(a, nom, erreurs)
        themes = a.get("themes")
        if not isinstance(themes, list) or not themes or any(t not in THEMES for t in themes):
            erreurs.append(f"{nom} : « themes » doit être une liste non vide parmi {sorted(THEMES)}")
        p = a.get("perimetre")
        if not isinstance(p, dict) or p.get("niveau") not in NIVEAUX:
            erreurs.append(f"{nom} : « perimetre.niveau » doit être france, region ou departement")
        elif p["niveau"] != "france" and not texte(p.get("code")):
            erreurs.append(f"{nom} : un périmètre {p['niveau']} doit avoir son code INSEE")
        if "dateLimite" not in a:
            erreurs.append(f"{nom} : « dateLimite » manque (null s'il n'y en a pas)")
        elif a["dateLimite"] is not None and not jour_valable(a["dateLimite"]):
            erreurs.append(f"{nom} : « dateLimite » n'est ni null ni une date AAAA-MM-JJ")
    _ids_uniques(liste, erreurs)
    if not liste:
        erreurs.append("la liste des aides est vide : rien n'est publié")
    if ancien is not None and isinstance(ancien, dict) and isinstance(ancien.get("aides"), list):
        avant = len(ancien["aides"])
        if avant and len(liste) * 2 < avant:
            erreurs.append(f"la liste perd plus de la moitié des aides ({avant} → {len(liste)}) : rien n'est publié")
    return erreurs


def verifier_regles(donnees):
    """Les raisons de refuser ce fichier de règles (liste vide : il est bon)."""
    erreurs, liste = _entete(donnees, "regles")
    for n, r in enumerate(liste):
        nom = f"règle {n + 1}"
        if not isinstance(r, dict):
            erreurs.append(f"{nom} : ce n'est pas un objet")
            continue
        nom = f"règle {n + 1} ({r.get('id', '?')})"
        _communs(r, nom, erreurs)
        if r.get("organisme") not in ORGANISMES:
            erreurs.append(f"{nom} : « organisme » doit être MSA ou Impôts")
        c = r.get("conditions", {})
        if not isinstance(c, dict):
            erreurs.append(f"{nom} : « conditions » doit être un objet")
            c = {}
        for k, v in c.items():
            if k in CONDITIONS_ENTIERES:
                if not isinstance(v, int) or isinstance(v, bool) or v <= 0:
                    erreurs.append(f"{nom} : la condition « {k} » doit être un nombre entier positif")
            elif k in CONDITIONS_OUI_NON:
                if not isinstance(v, bool):
                    erreurs.append(f"{nom} : la condition « {k} » doit être true ou false")
            else:
                erreurs.append(f"{nom} : condition inconnue « {k} » (l'appli ne sait pas l'évaluer)")
        if "montantTexte" in r and r["montantTexte"] is not None and not texte(r["montantTexte"]):
            erreurs.append(f"{nom} : « montantTexte » doit être un texte")
    _ids_uniques(liste, erreurs)
    return erreurs


def _lire(chemin):
    with open(chemin, encoding="utf-8") as f:
        return json.load(f)


def main(args):
    regles = args[:1] == ["--regles"]
    if regles:
        args = args[1:]
    if len(args) not in (1, 2) or (regles and len(args) != 1):
        print(__doc__)
        return 1
    try:
        donnees = _lire(args[0])
        ancien = _lire(args[1]) if len(args) == 2 else None
    except (OSError, ValueError) as e:
        print(f"Refusé : fichier illisible ({e}).")
        return 1
    erreurs = verifier_regles(donnees) if regles else verifier_aides(donnees, ancien)
    if erreurs:
        print("Refusé :")
        for e in erreurs:
            print(f"- {e}")
        return 1
    n = len(donnees.get("regles" if regles else "aides", []))
    print(f"Bon : {n} {'règles' if regles else 'aides'}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Met en ligne la version des aides préparée par controler.py (accord du propriétaire : 05/12/2026, puis « tout lancer », 27/12/2026).

    python3 -I publier.py dossier_de_la_proposition resultat.json

Ne publie que si tout est vrai : le dossier est propre et à jour, la version part bien de la liste en ligne, elle est du
jour, elle change quelque chose, et le vérificateur, relancé ici, dit « Bon ». N'envoie qu'aides.json et journal.md.
Relit ensuite la liste en ligne ; si elle est abîmée, remet la version d'avant.
Résultat : {"publie": bool, "etat": "bon" | "probleme" | "pas-verifie", "resume"}. Code 0, 1 ou 2.
"""

import datetime
import json
import os
import re
import subprocess
import sys
import time

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)

import aides_ministere as ministere  # noqa: E402
import controler  # noqa: E402
import verifier  # noqa: E402

ATTENTE_S = 420  # GitHub met la page à jour en une à trois minutes


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, timeout=90, check=False,
                       env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
    if r.returncode:
        raise ministere.Refus(f"git {args[0]} a échoué ({(r.stderr.strip().splitlines() or ['sans raison'])[-1][:160]})")
    return r.stdout.strip()


def publier(repo, dossier, jour, en_ligne, sites, attente=ATTENTE_S, pause=15):
    def dire(publie, etat, resume):
        return {"publie": publie, "etat": etat, "resume": resume}

    def lire(chemin):
        with open(chemin, encoding="utf-8") as f:
            return json.load(f)
    chemin = os.path.join(dossier, "aides.json")
    if not os.path.exists(chemin):
        return dire(False, "bon", "Pas de nouvelle version à publier.")
    nouveau, avant = lire(chemin), lire(os.path.join(dossier, "aides-avant.json"))
    if nouveau.get("misAJourLe") != jour:
        raise ministere.Refus("la version préparée n'est pas celle d'aujourd'hui")
    lignes = controler.differences(avant, nouveau)  # refuse aussi un trop grand changement
    source = lambda x: (x.get("sourceMinistere") or {}).get("donneesDu") or ""  # noqa: E731
    if not lignes and source(nouveau) <= source(avant):
        return dire(False, "bon", "Rien à changer en ligne.")
    if git(repo, "branch", "--show-current") != "main" or git(repo, "status", "--porcelain"):
        raise ministere.Refus("le dossier des aides contient un travail en cours")
    git(repo, "pull", "--ff-only", "-q")
    if git(repo, "rev-parse", "HEAD") != git(repo, "rev-parse", "origin/main"):
        raise ministere.Refus("le dossier des aides n'est pas pareil que GitHub")
    aides = os.path.join(repo, "aides.json")
    if lire(aides) != avant or json.loads(en_ligne()) != avant:
        raise ministere.Refus("la liste en ligne a changé depuis la préparation")
    erreurs = verifier.verifier_aides(nouveau, avant, sites)
    if erreurs:
        raise ministere.Refus("le vérificateur refuse : " + " ; ".join(erreurs[:3]))

    journal = os.path.join(repo, "journal.md")
    with open(journal, encoding="utf-8") as f:
        texte = f.read()
    section = f"## {jour} — mise à jour automatique (données du ministère du {source(nouveau) or 'inconnu'})\n\n"
    section += "\n".join(f"- {x}" for x in [f"{len(nouveau['aides'])} aides en tout.", *(lignes or ["Aucun changement."])]) + "\n\n"
    k = re.search(r"^## ", texte, re.M)
    k = k.start() if k else len(texte)
    depart = git(repo, "rev-parse", "HEAD")
    try:
        ministere.ecrire(aides, json.dumps(nouveau, ensure_ascii=False, indent=2) + "\n")
        ministere.ecrire(journal, texte[:k] + section + texte[k:])
        git(repo, "add", "aides.json", "journal.md")
        git(repo, "commit", "-q", "-m", f"Veille du {jour} (automatique)")
        git(repo, "push", "-q", "origin", "main")
    except Exception:
        # Rien n'est parti : on remet ces deux fichiers, et eux seuls, comme avant (le dossier était propre).
        git(repo, "reset", "-q", "--soft", depart)
        git(repo, "restore", "--staged", "--worktree", "aides.json", "journal.md")
        raise

    fin, vu = time.monotonic() + attente, None
    while True:
        try:
            vu = json.loads(en_ligne())
        except Exception:  # noqa: BLE001 - illisible ou muette : on relit jusqu'à la fin
            vu = None
        if vu == nouveau:
            n = len(lignes)
            return dire(True, "bon", f"Mise en ligne faite et relue : {n} changement{'s' if n > 1 else ''}, {len(nouveau['aides'])} aides.")
        if time.monotonic() > fin:
            break
        time.sleep(pause)
    if vu == avant:
        return dire(True, "pas-verifie", "Version envoyée, mais la page en ligne montre encore celle d'avant.")
    if vu is None:
        try:
            en_ligne()
        except Exception:  # noqa: BLE001
            return dire(True, "pas-verifie", "Version envoyée, mais la page en ligne ne répond pas.")
    git(repo, "revert", "--no-edit", "HEAD")
    git(repo, "push", "-q", "origin", "main")
    return dire(False, "probleme", "La liste en ligne était abîmée après l'envoi : la version d'avant a été remise.")


def main(args):
    if len(args) != 2:
        print(__doc__)
        return 2
    try:
        r = publier(ICI, args[0], datetime.date.today().isoformat(), lambda: controler.lire_en_ligne("aides.json"), verifier.sites_permis())
    except ministere.Refus as e:
        r = {"publie": False, "etat": "probleme", "resume": f"Pas de mise en ligne : {e}."}
    except Exception as e:  # noqa: BLE001 - jamais un faux « bon »
        r = {"publie": False, "etat": "pas-verifie", "resume": f"Mise en ligne pas vérifiée ({type(e).__name__} : {str(e)[:160]})."}
    ministere.ecrire(args[1], json.dumps(r, ensure_ascii=False, indent=2) + "\n")
    print(f"{r['etat']} : {r['resume']}")
    return {"bon": 0, "probleme": 1}.get(r["etat"], 2)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

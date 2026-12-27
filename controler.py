"""Contrôle quotidien des aides publiées, et préparation de la version suivante. Ne publie rien : c'est publier.py.

    python3 -I controler.py resultat.json                          contrôle la liste en ligne
    python3 -I controler.py resultat.json --proposition dossier    et prépare la prochaine version dans ce dossier
    python3 -I controler.py resultat.json --erreurs-glissees       prouve que des erreurs glissées exprès sont attrapées

Résultat : {"quand", "etat": "bon" | "probleme" | "pas-verifie", "resume", "details": [],
"publiable": bool, "reglable": bool}. Code 0, 1 ou 2. « publiable » : une version suivante est prête. « reglable » : la mise en ligne de la proposition suffit à régler le problème.

Le dossier de proposition reçoit `aides.json` (la version proposée, passée par verifier.py), `aides-avant.json` (la liste
en ligne, pour revenir en arrière) et `differences.md`. Une proposition refusée n'y laisse que la raison.

Règles de robot.md : une page disparue (404, 410, vérifiée deux fois) retire l'aide ; une page en panne ne retire rien,
elle est seulement écrite. Ce programme ne lit pas ce que disent les pages : un montant ou une condition qui change sur
une page officielle ne se voit pas ici, seule la relecture de la veille le voit.
Python 3.9 ou plus, sans paquet à installer. Moins de 10 minutes (les pages s'arrêtent à 6, le reste à 9).
"""

import collections
import copy
import datetime
import json
import os
import re
import signal
import subprocess
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)

import aides_ministere as ministere  # noqa: E402
import verifier  # noqa: E402

PUBLIE = "https://teiki5320.github.io/culticlair-veille/"
MUETTES_MAX = 0.35  # part des pages sans réponse au-delà de laquelle c'est notre réseau, pas les sites
DISPARUES_MAX = 0.15
CHANGEES_MAX = 0.15  # part des aides dont le texte, la date, le lien ou la zone change en une fois
AJOUTEES_MAX = 0.30
MINISTERE_EN_RETARD = 14  # jours : la liste du ministère sort chaque lundi
RELECTURE_MAX = 30  # jours depuis que nos propres aides ont été relues
DUREE_PAGES_S = 360
DUREE_MAX_S = 540
DETAILS_MAX = 80

# Ce que le contrôle lit du monde ; les tests et les erreurs glissées en donnent un faux.
#   publie() → octets d'aides.json en ligne ; pages(liens) → {lien: presente, disparue ou muette} ;
#   ministere() → (octets du CSV, sa date) ; jour : AAAA-MM-JJ.
Monde = collections.namedtuple("Monde", "publie pages ministere jour")
Proposition = collections.namedtuple("Proposition", "avant nouveau changements")


# --- Les pages officielles --------------------------------------------------------------------------------------------


def introuvable(corps):
    """Une page qui répond « 200 » mais dont le titre dit qu'elle n'existe pas."""
    m = re.search(rb"<title[^>]*>(.*?)</title>", corps, re.I | re.S)
    titre = ministere.simple(m.group(1).decode("utf-8", "replace")) if m else ""
    return bool(re.search(r"\b(page (introuvable|non trouvee|not found)|not found|erreur 404|404 (not found|erreur|page))\b", titre))


def lire_page(url):
    """« presente », « disparue » (404, 410, renvoi à l'accueil, titre « introuvable ») ou « muette »."""
    propre = urlsplit(url)._replace(fragment="").geturl()
    try:
        demande = urllib.request.Request(propre, headers={"User-Agent": ministere.AGENT, "Accept": "text/html,*/*"})
        with urllib.request.urlopen(demande, timeout=20) as r:
            arrivee, corps = urlsplit(r.geturl()).path.strip("/"), r.read(300_000)
        if (urlsplit(propre).path.strip("/") and not arrivee) or introuvable(corps):
            return "disparue"
        return "presente"
    except urllib.error.HTTPError as e:
        if e.code in (404, 410):
            return "disparue"
    except Exception:  # noqa: BLE001 - réseau, certificat, adresse : on ne sait pas
        pass
    # Deuxième lecture avec curl, comme le demande robot.md : certains sites ne répondent pas à Python.
    try:
        r = subprocess.run(
            ["/usr/bin/curl", "-sS", "-L", "--proto", "=https", "--proto-redir", "=https,http", "-A", ministere.AGENT, "--max-time", "20",
             "-o", os.devnull, "-w", "%{http_code}", "--", propre], capture_output=True, text=True, timeout=30, check=False)
        return {"200": "presente", "404": "disparue", "410": "disparue"}.get(r.stdout.strip(), "muette")
    except (OSError, subprocess.SubprocessError):
        return "muette"


def voir_pages(urls, lire=lire_page, pause=1.0, duree=DUREE_PAGES_S):
    """L'état de chaque page. Un site à la fois pour chaque adresse, sans le presser ; trois silences de suite : on le
    laisse tranquille. Une disparition est lue deux fois. Le temps écoulé : les pages pas vues sont « muettes »."""
    fin = time.monotonic() + duree
    par_site = collections.defaultdict(list)
    for u in urls:
        par_site[urlsplit(u).hostname].append(u)

    def un_site(liens):
        r, silences = {}, 0
        for n, u in enumerate(liens):
            if silences >= 3 or time.monotonic() > fin:
                r[u] = "muette"
                continue
            if n:
                time.sleep(pause)
            etat = lire(u)
            if etat == "disparue":
                time.sleep(pause)
                etat = lire(u)
            silences = silences + 1 if etat == "muette" else 0
            r[u] = etat
        return r

    etats = {}
    with ThreadPoolExecutor(12) as pool:
        for r in pool.map(un_site, par_site.values()):
            etats.update(r)
    return etats


# --- La nouvelle version ----------------------------------------------------------------------------------------------


def contenu(a):
    """Ce qu'un agriculteur lit d'une aide, sans la date de la liste du ministère ni celle de la relecture."""
    a = {k: v for k, v in a.items() if k != "verifieLe"}
    a["resume"] = re.sub(r" Source : ministère de l'Agriculture, Aides Agri, liste du [0-9/]+\.$", "", a["resume"])
    return a


def differences(avant, nouveau):
    """Les lignes de differences.md, ou Refus si la liste change trop d'un coup."""
    a, n = ({x["id"]: x for x in f["aides"]} for f in (avant, nouveau))
    ajoutees = [n[i] for i in n if i not in a]
    retirees = [a[i] for i in a if i not in n]
    changees = [(a[i], n[i]) for i in n if i in a and contenu(a[i]) != contenu(n[i])]
    # Les fermetures normales (date passée) et les pertes en masse sont jugées par verifier.py.
    if len(changees) > max(3, CHANGEES_MAX * len(a)):
        raise ministere.Refus(f"{len(changees)} aides changent d'un coup sur {len(a)}")
    if len(ajoutees) > max(3, AJOUTEES_MAX * len(a)):
        raise ministere.Refus(f"{len(ajoutees)} aides s'ajoutent d'un coup à {len(a)}")
    lignes = [f"Ajoutée : {x['titre']} ({x['id']})" for x in ajoutees]
    lignes += [f"Retirée : {x['titre']} ({x['id']})" for x in retirees]
    for x, y in changees:
        cx, cy = contenu(x), contenu(y)
        for k in sorted({*cx, *cy}):
            if cx.get(k) != cy.get(k):
                lignes.append(f"Changée : {y['titre']}, {k} : « {cx.get(k)} » → « {cy.get(k)} »")
    return lignes


def proposer(avant, monde, etats, sites):
    """La prochaine version : la liste du ministère du jour, sans les aides closes ni les pages disparues."""
    octets, donnees_du = monde.ministere()
    if monde.jour < avant["misAJourLe"]:
        raise ministere.Refus(f"la liste en ligne est datée du {avant['misAJourLe']}, après aujourd'hui")
    deja = (avant.get("sourceMinistere") or {}).get("donneesDu")
    if deja and donnees_du < deja:
        raise ministere.Refus(f"la liste du ministère ({donnees_du}) est plus vieille que la nôtre ({deja})")

    def etat(url):
        if url not in etats:
            etats.update(monde.pages([url]))
        return etats[url]
    nouveau, _ = ministere.construire(avant, ministere.lire_csv(octets), donnees_du, monde.jour, etat)
    # construire() ne regarde que les aides sans date ; robot.md retire toute aide dont la page a disparu.
    nouveau["aides"] = [a for a in nouveau["aides"] if etats.get(a["lien"]) != "disparue"]
    erreurs = verifier.verifier_aides(nouveau, avant, sites)
    if erreurs:
        raise ministere.Refus("le vérificateur refuse : " + " ; ".join(erreurs[:5]))
    return Proposition(avant, nouveau, differences(avant, nouveau)), donnees_du


def ecrire_proposition(dossier, proposition, resultat):
    os.makedirs(dossier, exist_ok=True)
    fichiers = {"aides.json": None, "aides-avant.json": None}
    if proposition:
        fichiers = {"aides.json": proposition.nouveau, "aides-avant.json": proposition.avant}
        lignes = proposition.changements or ["Aucun changement."]
        texte = "\n".join([f"# Version proposée le {proposition.nouveau['misAJourLe']}, préparée par controler.py", "",
                           f"{len(proposition.avant['aides'])} aides en ligne, {len(proposition.nouveau['aides'])} proposées.", "",
                           *(f"- {x}" for x in lignes), "",
                           "Revenir en arrière : remettre `aides-avant.json` à la place d'`aides.json` et le publier.", ""])
    else:
        texte = f"# Pas de version proposée\n\n{resultat['resume']}\n\n" + "\n".join(f"- {d}" for d in resultat["details"]) + "\n"
    for nom, donnees in fichiers.items():
        chemin = os.path.join(dossier, nom)
        if donnees is not None:
            ministere.ecrire(chemin, json.dumps(donnees, ensure_ascii=False, indent=2) + "\n")
        elif os.path.exists(chemin):
            os.remove(chemin)  # une vieille proposition ne doit pas être prise pour celle du jour
    ministere.ecrire(os.path.join(dossier, "differences.md"), texte)


# --- Le contrôle ------------------------------------------------------------------------------------------------------


def pluriel(n, un, plusieurs):
    return f"{n} {un if n < 2 else plusieurs}"


def controler(monde, local, sites):
    """(résultat, proposition ou None). [local] : l'aides.json de ce dossier, pour voir une liste en ligne amputée."""
    problemes, inconnus, infos = [], [], []
    quand = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

    def rendre(proposition=None, bon=""):
        etat = "probleme" if problemes else "pas-verifie" if inconnus else "bon"
        resume = " ".join([*problemes[:3], *inconnus[:2]]) or bon
        details = [*problemes, *inconnus, *infos]
        if len(details) > DETAILS_MAX:
            details = details[:DETAILS_MAX] + [f"… et {len(details) - DETAILS_MAX} autres"]
        reglable = proposition is not None and all(p.startswith(("Page d'aide disparue", "La liste du ministère du ")) for p in problemes)
        return {"quand": quand, "etat": etat, "resume": resume, "details": details, "publiable": proposition is not None, "reglable": reglable}, proposition

    # 1. La liste en ligne : sa forme, ses sites, et rien de perdu
    try:
        brut = monde.publie()
    except Exception as e:  # noqa: BLE001
        inconnus.append(f"La liste en ligne ne répond pas ({type(e).__name__}).")
        return rendre()
    try:
        pub = json.loads(brut)
        erreurs = verifier.verifier_aides(pub, local, sites)
    except Exception as e:  # noqa: BLE001
        problemes.append(f"La liste en ligne est illisible ({type(e).__name__}).")
        return rendre()
    if erreurs:
        problemes.append(f"La liste en ligne a {pluriel(len(erreurs), 'défaut', 'défauts')} : {erreurs[0]}.")
        problemes.extend(erreurs[1:])
        return rendre()
    aides = pub["aides"]

    # 2. Les dates passées, l'âge de la relecture
    closes = [a for a in aides if a["dateLimite"] and a["dateLimite"] < monde.jour]
    infos += [f"Close depuis le {a['dateLimite']}, cachée par l'appli et le site : {a['titre']}" for a in closes]
    nos = [a["verifieLe"] for a in aides if not a["id"].startswith(ministere.PREFIXE)]
    jour = datetime.date.fromisoformat(monde.jour)
    if nos and (jour - datetime.date.fromisoformat(max(nos))).days > RELECTURE_MAX:
        problemes.append(f"Nos {len(nos)} aides n'ont pas été relues depuis le {max(nos)} : la veille est arrêtée.")

    # 3. Les pages
    liens = {a["lien"] for a in aides}
    toutes = sorted(liens | {a["source"] for a in aides})
    etats = monde.pages(toutes)
    par_etat = collections.Counter(etats.values())
    muettes, disparues = par_etat["muette"], [u for u in toutes if etats[u] == "disparue"]
    if muettes > MUETTES_MAX * len(toutes) or len(disparues) > max(3, DISPARUES_MAX * len(toutes)):
        inconnus.append(f"{muettes} pages muettes et {len(disparues)} disparues sur {len(toutes)} : un problème de réseau est plus probable.")
        return rendre()
    for u in disparues:
        titres = " ; ".join(sorted({a["titre"] for a in aides if a["lien"] == u})[:3])
        if titres:
            problemes.append(f"Page d'aide disparue : {titres} ({u}).")
        else:
            infos.append(f"Page de lecture disparue (la page de l'aide répond) : {u}")
    infos += [f"N'a pas répondu, aide gardée : {u}" for u in toutes if etats[u] == "muette"]

    # 4. La nouvelle version
    proposition = None
    try:
        proposition, donnees_du = proposer(pub, monde, etats, sites)
        deja = (pub.get("sourceMinistere") or {}).get("donneesDu")
        if deja and donnees_du > deja:
            texte = f"La liste du ministère du {donnees_du} est sortie, la nôtre est celle du {deja}."
            (problemes if (jour - datetime.date.fromisoformat(deja)).days > MINISTERE_EN_RETARD else infos).append(texte)
    except ministere.Refus as e:
        # data.gouv.fr muet : on ne sait pas. Tout autre refus se regarde.
        (inconnus if "data.gouv.fr ne répond pas" in str(e) else problemes).append(f"Pas de nouvelle version : {e}.")
    except Exception as e:  # noqa: BLE001
        problemes.append(f"Pas de nouvelle version : fichier du ministère illisible ({type(e).__name__}).")
    if proposition:
        infos += [f"Proposition : {x}" for x in proposition.changements]
    presentes = par_etat["presente"]
    bon = f"{len(aides)} aides en ligne, {presentes} pages sur {len(toutes)} répondent"
    if muettes:
        bon += f" ({pluriel(muettes, 'page n' + chr(39) + 'a pas répondu', 'pages n' + chr(39) + 'ont pas répondu')}, pas vérifiées)"
    if closes:
        bon += f" ; {pluriel(len(closes), 'aide close', 'aides closes')} à retirer"
    if proposition:
        bon += f" ; version proposée : {pluriel(len(proposition.changements), 'changement', 'changements')}"
    return rendre(proposition, bon + ".")


# --- Les erreurs glissées exprès --------------------------------------------------------------------------------------


def erreurs_glissees(monde, local, sites):
    """Prend la vraie liste, les vraies pages et la vraie liste du ministère, glisse une erreur à la fois."""
    pub = json.loads(monde.publie())
    octets, donnees_du = monde.ministere()
    etats = monde.pages(sorted({a[k] for a in pub["aides"] for k in ("lien", "source")}))
    # Départ propre : ce qui est déjà disparu ou en retard aujourd'hui ne doit pas masquer l'erreur glissée.
    etats = {u: "muette" if e == "disparue" else e for u, e in etats.items()}
    for a in pub["aides"]:
        if a["dateLimite"] and a["dateLimite"] < monde.jour:
            a["dateLimite"] = monde.jour
    details, ratees = [], 0

    def essai(nom, attendu, juge=None, change=None, pages=None, csv=None, date=donnees_du, jour=monde.jour, brut=None, panne=None):
        nonlocal ratees
        p = copy.deepcopy(pub)
        if change:
            change(p["aides"])
        connus = {**etats, **(pages or {})}

        def lire_publie():
            if panne == "publie":
                raise OSError("panne")
            return brut if brut is not None else json.dumps(p).encode()

        def lire_ministere():
            if panne == "ministere":
                raise ministere.Refus("data.gouv.fr ne répond pas comme prévu (OSError)")
            return (octets if csv is None else csv), date
        faux = Monde(lire_publie, lambda us: {u: connus.get(u, "muette") for u in us}, lire_ministere, jour)
        r, prop = controler(faux, pub, sites)
        vue = r["etat"] == attendu and (juge is None or juge(r, prop))
        ratees += not vue
        details.append(f"{'Vue' if vue else 'PAS VUE'} : {nom} → {r['etat']} : {r['resume'][:220]}")

    x = next(a for a in pub["aides"] if a["dateLimite"] is None and not a["id"].startswith(ministere.PREFIXE))
    i, ident, lien = pub["aides"].index(x), x["id"], x["lien"]
    ids = lambda prop: {a["id"] for a in prop.nouveau["aides"]}  # noqa: E731
    hier = (datetime.date.fromisoformat(monde.jour) - datetime.timedelta(days=1)).isoformat()
    plus_tard = (datetime.date.fromisoformat(monde.jour) + datetime.timedelta(days=40)).isoformat()

    essai("rien de changé (témoin : ne doit pas crier)", "bon", lambda r, p: p is not None)
    essai("lien vers un site inconnu", "probleme", change=lambda a: a[i].update(lien="https://aides-agricoles.example/x"))
    essai("date limite impossible (31 février)", "probleme", change=lambda a: a[i].update(dateLimite="2027-02-31"))
    essai("résumé vide", "probleme", change=lambda a: a[i].update(resume=" "))
    essai("région sans code", "probleme", change=lambda a: a[i].update(perimetre={"niveau": "region"}))
    essai("aide en double", "probleme", change=lambda a: a.append(dict(a[i])))
    essai("un tiers de la liste en ligne perdu", "probleme", lambda r, p: p is None, change=lambda a: a.__delitem__(slice(0, len(a) // 3)))
    essai("liste en ligne coupée au milieu", "probleme", brut=json.dumps(pub).encode()[:5000])
    essai("aide close hier : dite, et retirée de la proposition", "bon",
          lambda r, p: "close" in r["resume"] and p and ident not in ids(p), change=lambda a: a[i].update(dateLimite=hier))
    essai("page d'aide disparue : dite, et retirée de la proposition", "probleme",
          lambda r, p: lien in " ".join(r["details"]) and p and ident not in ids(p), pages={lien: "disparue"})
    essai("page d'aide en panne : l'aide reste", "bon",
          lambda r, p: lien in " ".join(r["details"]) and p and ident in ids(p), pages={lien: "muette"})
    essai("toutes les pages « disparues » d'un coup : rien n'est retiré", "pas-verifie", lambda r, p: p is None, pages=dict.fromkeys(etats, "disparue"))
    essai("toutes les pages muettes", "pas-verifie", lambda r, p: p is None, pages=dict.fromkeys(etats, "muette"))
    essai("la liste en ligne ne répond pas", "pas-verifie", panne="publie")
    essai("data.gouv.fr ne répond pas", "pas-verifie", lambda r, p: p is None, panne="ministere")
    lignes = octets.decode("utf-8-sig")
    essai("fichier du ministère coupé au milieu", "probleme", lambda r, p: p is None, csv=octets[:len(octets) // 2])
    essai("colonne du ministère renommée", "probleme", lambda r, p: p is None, csv=lignes.replace("url_source", "adresse", 1).encode())
    fiches = ministere.lire_csv(octets)

    def en_csv(liste):
        import csv as module
        import io
        s = io.StringIO()
        w = module.DictWriter(s, list(liste[0]))
        w.writeheader()
        w.writerows(liste)
        return s.getvalue().encode()
    essai("la moitié des fiches du ministère a disparu", "probleme", lambda r, p: p is None, csv=en_csv(fiches[::2]))
    essai("tous les titres du ministère changent", "probleme", lambda r, p: p is None, csv=en_csv([{**f, "titre": f["titre"] + " bis"} for f in fiches]))
    essai("lien du ministère vers un site inconnu", "probleme", lambda r, p: p is None,
          csv=en_csv([{**fiches[0], "url_source": "https://aides-agricoles.example/x"}, *fiches[1:]]))
    essai("liste du ministère vieille de deux mois", "probleme", lambda r, p: p is None, date="2026-10-20")
    essai("personne n'a relu nos aides depuis plus d'un mois", "probleme", jour=plus_tard, date=plus_tard)
    n = len(details)
    return {
        "quand": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "etat": "probleme" if ratees else "bon",
        "resume": f"{n - ratees} essais sur {n} donnent le bon verdict.",
        "details": details,
    }


# --- Le passage -------------------------------------------------------------------------------------------------------


def lire_en_ligne(nom):
    demande = urllib.request.Request(PUBLIE + nom, headers={"User-Agent": ministere.AGENT, "Cache-Control": "no-cache"})
    with urllib.request.urlopen(demande, timeout=60) as r:
        return r.read()


def main(args):
    args = list(args)
    glissees = "--erreurs-glissees" in args
    if glissees:
        args.remove("--erreurs-glissees")
    dossier = None
    if "--proposition" in args[:-1]:
        k = args.index("--proposition")
        dossier = args[k + 1]
        del args[k:k + 2]
    if len(args) != 1 or args[0].startswith("-") or (glissees and dossier):
        print(__doc__)
        return 2

    def maintenant():
        return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

    def ecrire(r):
        ministere.ecrire(args[0], json.dumps(r, ensure_ascii=False, indent=2) + "\n")

    def trop_long(*_):
        raise TimeoutError(f"plus de {DUREE_MAX_S // 60} minutes")
    # Un résultat d'hier ne doit pas passer pour celui d'aujourd'hui si le programme est tué en route.
    ecrire({"quand": maintenant(), "etat": "pas-verifie", "resume": "Le contrôle a commencé et n'a pas fini.", "details": []})
    proposition = None
    signal.signal(signal.SIGALRM, trop_long)
    signal.alarm(DUREE_MAX_S)
    try:
        with open(os.path.join(ICI, "aides.json"), encoding="utf-8") as f:
            local = json.load(f)
        monde = Monde(lambda: lire_en_ligne("aides.json"), voir_pages, ministere.telecharger, datetime.date.today().isoformat())
        sites = verifier.sites_permis()
        if glissees:
            r = erreurs_glissees(monde, local, sites)
        else:
            r, proposition = controler(monde, local, sites)
            regles = verifier.verifier_regles(json.loads(lire_en_ligne("regles.json")))
            if regles:
                r.update(etat="probleme", reglable=False, resume=f"Les règles MSA et impôts en ligne ont un défaut : {regles[0]}. {r['resume']}")
                r["details"] = regles + r["details"]
    except Exception as e:  # noqa: BLE001 - un bogue ici ne doit jamais passer pour « bon »
        proposition = None
        r = {"quand": maintenant(), "etat": "pas-verifie", "resume": f"Pas pu vérifier ({type(e).__name__} : {str(e)[:160]}).", "details": []}
    signal.alarm(0)
    if dossier:
        ecrire_proposition(dossier, proposition, r)
    ecrire(r)
    print(f"{r['etat']} : {r['resume']}")
    for d in r["details"]:
        print(f"- {d}")
    return {"bon": 0, "probleme": 1}.get(r["etat"], 2)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

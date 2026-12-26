"""Ajoute à aides.json la liste officielle « Aides publiques aux agriculteurs et agricultrices » du ministère de
l'Agriculture (site Aides Agri, publiée chaque lundi sur data.gouv.fr, Licence Ouverte 2.0), en plus des nôtres.

    python3 -I aides_ministere.py                         lit data.gouv.fr, contrôle, écrit aides.json et journal.md
    python3 -I aides_ministere.py --essai                 fait tout, sans rien écrire
    python3 -I aides_ministere.py --sans-pages            n'ouvre pas les pages des aides sans date
    python3 -I aides_ministere.py --fichier f.csv --date AAAA-MM-JJ   lit un fichier déjà téléchargé

Code 0 : bon. Code 1 : refusé, la raison est écrite et aides.json reste tel qu'il était. Au moindre doute, rien ne
sort : colonne ou champ manquant, nombre d'aides qui chute, lien vers un site qui n'est pas dans la liste, fichier trop
vieux ou abîmé, vérificateur qui refuse.

Ce programme ne garde que ce que le ministère écrit : il ne rédige ni montant, ni date, ni condition. Nos aides ne sont
jamais modifiées ; les siennes ont un id qui commence par « aides-agri- » et sont refaites en entier à chaque passage.
"""

import argparse
import collections
import csv
import datetime
import hashlib
import io
import json
import os
import re
import sys
import unicodedata
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)

import verifier  # noqa: E402

JEU = "https://www.data.gouv.fr/datasets/aides-publiques-aux-agriculteurs-et-agricultrices/"
API = "https://www.data.gouv.fr/api/1/datasets/aides-publiques-aux-agriculteurs-et-agricultrices/"
RESSOURCE = "3f22ab4a-b5f6-4c3f-81d9-1a22a8dce892"  # « schéma détaillé et exhaustif »
PREFIXE = "aides-agri-"
AGENT = "Mozilla/5.0 (compatible; veille-aides)"

COLONNES = {
    "id", "titre", "promesse", "porteurs", "programmes_parents", "url_source", "eligibilite_geographique",
    "date_cloture", "date_mise_a_jour",
}
OBLIGATOIRES = ("id", "titre", "promesse", "porteurs", "url_source", "date_mise_a_jour")
AGE_MAX_JOURS = 35  # la liste sort chaque lundi : plus d'un mois sans nouveau fichier, on n'y touche plus
FICHES_MIN = 60  # 114 le 21/12/2026
CHUTE_MAX = 0.15
GROUPE_MIN = 5  # au moins 5 fiches sur la même page officielle : une seule entrée, qui les cite

# Les sites officiels permis sont ceux du vérificateur (verifier.SITES_OFFICIELS).
# Sites d'associations ou de réseaux cités par le ministère, vus un par un le 26/12/2026 : leurs aides ne sont pas
# reprises (écrites au journal). Un site qui n'est dans aucune des deux listes arrête tout, le temps qu'on le classe.
SITES_ECARTES = {
    "actinitiative.org", "federation-flame.org", "fondation-patrimoine.org", "vte-france.fr", "lecoqvert.fr",
    "reagir-en-agriculture.fr", "lpo.fr",
}

# La même aide, écrite chez nous et chez le ministère avec deux pages différentes (comparées à la main le 26/12/2026) :
# fiche du ministère → notre id. La nôtre reste ; la leur revient quand la nôtre n'est plus dans la liste.
MEMES_AIDES = {
    "2310": "agriculture-gouv-fr-gazole-non-routier-jusqua-35-centimes-par-litre-de-soutien-pour-les-agriculteurs-grace-aux-mesures",
    "2571": "agriculture-gouv-fr-les-aides-surfaciques-au-developpement-rural",
}

REGIONS = {"01", "02", "03", "04", "06", "11", "24", "27", "28", "32", "44", "52", "53", "75", "76", "84", "93", "94"}

# Le rayon de l'appli où ranger l'aide, d'après les mots du ministère ; sans mot connu : « autres ».
THEMES = [
    ("installation", r"\b(installer|installation d.un (jeune|agriculteur)|transmission|transmettre|reprendre)\b"),
    ("bio", r"\b(agriculture biologique|avenir bio)\b"),
    ("elevage", r"\b(eleveurs?|elevage|troupeaux?|bovins?|pastorale?s?|pastoraux|laits?)\b"),
    ("haies", r"\b(haies?|biodiversite|pour la nature|agroenvironnementales)\b"),
    ("energie", r"\b(energies?|carburant|gnr|gazole|methanisation|solaire|chaleur|chaufferies?|carbone|action climat|eco-flux)\b"),
    ("eau", r"\b(protection contre la secheresse|irrigation|gestion de l.eau)\b"),
    ("batiments", r"\b(serres?|batiments?)\b"),
    ("materiel", r"\b(materiels?|equipements?|cuma)\b"),
    ("formation", r"\b(mooc|formations?)\b"),
]


class Refus(Exception):
    """Rien ne doit sortir ; la raison est le message."""


def simple(t):
    """Le texte en minuscules, sans accents, mots séparés par une espace."""
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return " ".join(re.findall(r"[a-z0-9]+", t))


def propre(t):
    """Une ligne de texte, sans mise en forme Markdown ni pictogramme."""
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"\*\*|__|`|^#+\s*", "", t, flags=re.M)
    t = "".join(c for c in t if unicodedata.category(c) not in {"So", "Cs", "Co", "Cn"})
    return re.sub(r"\s+", " ", t).strip()


def hote(url):
    return (urlsplit(url).hostname or "").lower()


def dans(h, sites):
    return any(h == s or h.endswith("." + s) for s in sites)


def cle_lien(url):
    """Le lien sans https, www, ancre ni barre finale : deux écritures de la même page donnent la même clé."""
    p = urlsplit(url)
    return f"{hote(url).removeprefix('www.')}{p.path.rstrip('/')}?{p.query}".rstrip("?").lower()


def jour(v, nom, champ):
    """AAAA-MM-JJ d'une date du ministère, ou None si elle est vide ; illisible : refus."""
    v = (v or "").strip()
    if v == "":
        return None
    if not verifier.jour_valable(v[:10]):
        raise Refus(f"{nom} : « {champ} » illisible ({v[:30]})")
    return v[:10]


def lire_csv(octets):
    """Les fiches du ministère, toutes complètes ; sinon refus."""
    try:
        texte = octets.decode("utf-8-sig")
    except UnicodeDecodeError as e:
        raise Refus("le fichier du ministère n'est pas lisible (UTF-8 attendu)") from e
    csv.field_size_limit(10_000_000)
    lecteur = csv.DictReader(io.StringIO(texte, newline=""))
    absentes = COLONNES - set(lecteur.fieldnames or [])
    if absentes:
        raise Refus(f"colonnes manquantes dans le fichier du ministère : {', '.join(sorted(absentes))}")
    fiches = list(lecteur)
    vus = set()
    for f in fiches:
        nom = f"fiche {f.get('id') or '?'}"
        if None in f or None in f.values():
            raise Refus(f"{nom} : ligne coupée")
        for champ in OBLIGATOIRES:
            if f[champ].strip() == "":
                raise Refus(f"{nom} : « {champ} » manque")
        if not re.fullmatch(r"[0-9]+", f["id"]):
            raise Refus(f"{nom} : identifiant inattendu")
        if f["id"] in vus:
            raise Refus(f"{nom} : en double")
        vus.add(f["id"])
    return fiches


def organisme(fiche):
    try:
        noms = [p for p in json.loads(fiche["porteurs"]) if p.get("nom")]
        principal = next((p for p in noms if p.get("role") == "diffuseur"), noms[0])["nom"]
    except (ValueError, IndexError, AttributeError, TypeError) as e:
        raise Refus(f"fiche {fiche['id']} : « porteurs » illisible") from e
    principal = propre(principal)
    if "ministère de l’agriculture" in principal.lower() or "ministère de l'agriculture" in principal.lower():
        return "Ministère de l'Agriculture"
    return {"FranceAgrimer": "FranceAgriMer", "Mutualité sociale agricole": "MSA"}.get(principal, principal)


def themes(texte):
    t = simple(texte)
    return [nom for nom, motif in THEMES if re.search(motif, t)][:3] or ["autres"]


def perimetres(fiche):
    """Les périmètres de l'appli. Zone non précisée par le ministère : France entière (comme sur Aides Agri)."""
    codes = [c for c in fiche["eligibilite_geographique"].split("|") if c]
    if not codes or "PAYS-99100" in codes:
        return [{"niveau": "france"}]
    r = []
    for c in codes:
        genre, _, code = c.partition("-")
        if genre == "REG" and code in REGIONS:
            r.append({"niveau": "region", "code": code})
        elif genre == "DEP" and re.fullmatch(r"[0-9]{2,3}|2[AB]", code):
            r.append({"niveau": "departement", "code": code})
        elif genre not in {"COM", "TOM"}:  # collectivités d'outre-mer : l'appli ne les connaît pas
            raise Refus(f"fiche {fiche['id']} : zone inconnue « {c} »")
    if not r:
        raise Refus(f"fiche {fiche['id']} : aucune zone lisible")
    return r


def convertir(fiches, nos_aides, donnees_du, aujourdhui):
    """Les entrées du ministère au format de l'appli, et ce qui a été laissé de côté : [(raison, titre)]."""
    ecartees = []
    nos_liens = {cle_lien(a["lien"]) for a in nos_aides}
    nos_titres = {(simple(a["titre"]), json.dumps(a["perimetre"], sort_keys=True)) for a in nos_aides}
    nos_ids = {a["id"] for a in nos_aides}
    mention = f"Source : ministère de l'Agriculture, Aides Agri, liste du {fr(donnees_du)}."
    gardees = []
    inconnus = set()
    for f in fiches:
        titre, lien = propre(f["titre"]), f["url_source"].strip()
        fin = jour(f["date_cloture"], f"fiche {f['id']}", "date_cloture")
        relue = jour(f["date_mise_a_jour"], f"fiche {f['id']}", "date_mise_a_jour")
        h = hote(lien)
        if not lien.startswith("https://") or not (dans(h, verifier.SITES_OFFICIELS) or dans(h, SITES_ECARTES)):
            inconnus.add(f"{lien[:80]} (fiche {f['id']})")
            continue
        if fin is not None and fin < aujourdhui:
            ecartees.append(("close", f"{titre} (depuis le {fr(fin)})"))
        elif not dans(h, verifier.SITES_OFFICIELS):
            ecartees.append(("site non officiel", f"{titre} ({h})"))
        elif cle_lien(lien) in nos_liens or MEMES_AIDES.get(f["id"]) in nos_ids:
            ecartees.append(("déjà chez nous", titre))
        else:
            gardees.append((f, titre, lien, fin, relue))
    if inconnus:
        raise Refus("lien vers un site ni officiel ni classé : " + " ; ".join(sorted(inconnus)))

    par_page = collections.defaultdict(list)
    for g in gardees:
        par_page[cle_lien(g[2]), g[3], json.dumps(perimetres(g[0]))].append(g)
    entrees = []
    for groupe in par_page.values():
        if len(groupe) >= GROUPE_MIN:
            entrees.append(regrouper(groupe))
        else:
            for f, titre, lien, fin, relue in groupe:
                entrees.append((f["id"], f, titre, propre(f["promesse"]), lien, fin, relue))
    aides = []
    for ident, f, titre, resume, lien, fin, relue in entrees:
        zones = perimetres(f)
        for p in zones:
            if (simple(titre), json.dumps(p, sort_keys=True)) in nos_titres:
                ecartees.append(("déjà chez nous", titre))
                continue
            aides.append({
                "id": PREFIXE + ident + ("" if len(zones) == 1 else f"-{p['niveau'][0]}{p['code'].lower()}"),
                "titre": titre,
                "organisme": organisme(f),
                "resume": f"{resume}{'' if resume[-1] in '.!?' else '.'} {mention}",
                "themes": themes(f"{titre} {resume}"),
                "perimetre": p,
                "dateLimite": fin,
                "lien": lien,
                "source": JEU,
                "verifieLe": relue,
            })
    return aides, ecartees


def regrouper(groupe):
    """Plusieurs fiches sur une même page officielle : une entrée, au nom de leur programme, qui cite chacune."""
    groupe = sorted(groupe, key=lambda g: int(g[0]["id"]))
    programmes = collections.Counter(
        propre(p) for g in groupe for p in g[0]["programmes_parents"].split("|")
        if propre(p) and not propre(p).startswith(("PAC", "Plan Stratégique", "Avenir Montagnes"))
    )
    f, _, lien, fin, _ = groupe[0]
    titre = programmes.most_common(1)[0][0] if programmes else f"{groupe[0][1]} et {len(groupe) - 1} autres aides"
    page = hashlib.sha1(cle_lien(lien).encode()).hexdigest()[:8]
    resume = f"{len(groupe)} aides sur la même page officielle : " + " ; ".join(g[1] for g in groupe) + "."
    return f"page-{page}", f, titre, resume, lien, fin, max(g[4] for g in groupe)


def fr(j):
    return f"{j[8:10]}/{j[5:7]}/{j[:4]}"


# --- Les pages officielles des aides sans date ------------------------------------------------------------------------


def etat_page(url):
    """« presente », « disparue » (404, 410, ou renvoi à l'accueil du site) ou « muette » (refus, panne, délai)."""
    try:
        demande = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "text/html,*/*"})
        with urllib.request.urlopen(demande, timeout=25) as r:
            arrivee = urlsplit(r.geturl()).path.strip("/")
        depart = urlsplit(url).path.strip("/")
        return "disparue" if depart and not arrivee else "presente"
    except urllib.error.HTTPError as e:
        return "disparue" if e.code in (404, 410) else "muette"
    except Exception:  # noqa: BLE001 - réseau, certificat, adresse : on ne sait pas, donc on garde l'aide
        return "muette"


def retirer_pages_disparues(aides, etat=etat_page):
    """Les aides à garder, celles dont la page officielle a disparu, et les pages muettes. Seules les aides sans date
    sont regardées : une aide sans date reste affichée tant que sa page officielle la présente."""
    sans_date = sorted({a["lien"] for a in aides if a["dateLimite"] is None})
    with ThreadPoolExecutor(8) as pool:
        etats = dict(zip(sans_date, pool.map(etat, sans_date)))
    disparues = [u for u, e in etats.items() if e == "disparue"]
    if len(disparues) > 3 and len(disparues) > CHUTE_MAX * len(sans_date):
        raise Refus(f"{len(disparues)} pages disparues sur {len(sans_date)} : un problème de réseau est plus probable")
    perdue = {a["id"] for a in aides if a["dateLimite"] is None and etats[a["lien"]] == "disparue"}
    return (
        [a for a in aides if a["id"] not in perdue],
        [a for a in aides if a["id"] in perdue],
        [u for u, e in etats.items() if e == "muette"],
    )


# --- Le passage -------------------------------------------------------------------------------------------------------


def construire(ancien, fiches, donnees_du, aujourdhui, etat=etat_page):
    """Le nouveau fichier et la section du journal ; Refus si quelque chose cloche."""
    age = (datetime.date.fromisoformat(aujourdhui) - datetime.date.fromisoformat(donnees_du)).days
    if not 0 <= age <= AGE_MAX_JOURS:
        raise Refus(f"la liste du ministère date du {fr(donnees_du)} : trop vieille ou dans le futur")
    avant = (ancien.get("sourceMinistere") or {}).get("fiches")
    if len(fiches) < FICHES_MIN or (avant and len(fiches) < avant * (1 - CHUTE_MAX)):
        raise Refus(f"le nombre de fiches du ministère chute ({avant or 114} → {len(fiches)})")
    nos = [a for a in ancien["aides"] if not a["id"].startswith(PREFIXE)]
    nos_closes = [a for a in nos if a["dateLimite"] is not None and a["dateLimite"] < aujourdhui]
    nos = [a for a in nos if a not in nos_closes]
    leurs, ecartees = convertir(fiches, nos, donnees_du, aujourdhui)
    muettes = []
    disparues = []
    tout = nos + leurs
    if etat is not None:
        tout, disparues, muettes = retirer_pages_disparues(tout, etat)
    nouveau = {
        "version": 1,
        "misAJourLe": aujourdhui,
        "sourceMinistere": {
            "nom": "Aides publiques aux agriculteurs et agricultrices (ministère de l'Agriculture, Aides Agri)",
            "lien": JEU,
            "licence": "Licence Ouverte 2.0",
            "donneesDu": donnees_du,
            "fiches": len(fiches),
        },
        "aides": sorted(tout, key=lambda a: a["id"]),
    }
    erreurs = verifier.verifier_aides(nouveau, ancien, verifier.sites_permis())
    if erreurs:
        raise Refus("le vérificateur refuse : " + " ; ".join(erreurs[:10]))
    ids_avant = {a["id"] for a in ancien["aides"]}
    ids_apres = {a["id"] for a in nouveau["aides"]}
    lignes = [
        f"## {aujourdhui} — liste du ministère (données du {fr(donnees_du)}, {len(fiches)} fiches)",
        "",
        f"- {len(nouveau['aides'])} aides en tout, dont {sum(i.startswith(PREFIXE) for i in ids_apres)} du ministère.",
    ]
    lignes += par_titre("Ajoutée", [a for a in nouveau["aides"] if a["id"] not in ids_avant])
    lignes += par_titre("Retirée", [a for a in ancien["aides"] if a["id"] not in ids_apres])
    lignes += [f"- Pas reprise ({raison}) : {titre}." for raison, titre in sorted(ecartees)]
    lignes += [f"- Page officielle disparue : {a['titre']} ({a['lien']})." for a in disparues]
    lignes += [f"- Page qui n'a pas répondu, aide gardée : {u}" for u in sorted(muettes)]
    return nouveau, "\n".join(lignes) + "\n"


def par_titre(mot, aides):
    """Une ligne de journal par titre ; une aide présente dans plusieurs régions n'est écrite qu'une fois."""
    n = collections.Counter(a["titre"] for a in aides)
    return [f"- {mot} : {t}" + (f" ({k} régions)." if k > 1 else ".") for t, k in sorted(n.items())]


def telecharger():
    """Le fichier du ministère et sa date, contrôlé par son empreinte."""
    def lire(url):
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": AGENT}), timeout=60) as r:
            return r.read()
    try:
        jeu = json.loads(lire(API))
        if jeu.get("license") != "lov2":
            raise Refus(f"la licence du jeu de données a changé ({jeu.get('license')})")
        r = next(x for x in jeu["resources"] if x["id"] == RESSOURCE)
        if hote(r["url"]) != "static.data.gouv.fr":
            raise Refus("le fichier du ministère n'est plus sur data.gouv.fr")
        octets = lire(r["url"])
        if r["checksum"]["type"] == "sha1" and hashlib.sha1(octets).hexdigest() != r["checksum"]["value"]:
            raise Refus("le fichier du ministère est arrivé abîmé (empreinte différente)")
        return octets, r["last_modified"][:10]
    except Refus:
        raise
    except Exception as e:  # noqa: BLE001
        raise Refus(f"data.gouv.fr ne répond pas comme prévu ({type(e).__name__})") from e


def ecrire(chemin, texte):
    """Écrit à côté puis remplace : jamais un fichier à moitié écrit."""
    with open(chemin + ".nouveau", "w", encoding="utf-8") as f:
        f.write(texte)
    os.replace(chemin + ".nouveau", chemin)


def main(args=None):
    p = argparse.ArgumentParser(description="Ajoute la liste officielle du ministère à aides.json.")
    p.add_argument("--fichier")
    p.add_argument("--date")
    p.add_argument("--sans-pages", action="store_true")
    p.add_argument("--essai", action="store_true")
    p.add_argument("--dossier", default=ICI)
    o = p.parse_args(args)
    chemin, journal = os.path.join(o.dossier, "aides.json"), os.path.join(o.dossier, "journal.md")
    try:
        if bool(o.fichier) != bool(o.date) or (o.date and not verifier.jour_valable(o.date)):
            raise Refus("--fichier et --date AAAA-MM-JJ vont ensemble")
        with open(chemin, encoding="utf-8") as f:
            ancien = json.load(f)
        if o.fichier:
            with open(o.fichier, "rb") as f:
                octets, donnees_du = f.read(), o.date
        else:
            octets, donnees_du = telecharger()
        aujourdhui = datetime.date.today().isoformat()
        nouveau, section = construire(ancien, lire_csv(octets), donnees_du, aujourdhui, None if o.sans_pages else etat_page)
    except (Refus, OSError, ValueError, KeyError, TypeError) as e:
        print(f"Refusé, la liste d'avant reste en place : {e}")
        return 1
    print(section)
    if o.essai:
        print("Essai : rien n'a été écrit.")
        return 0
    ecrire(chemin, json.dumps(nouveau, ensure_ascii=False, indent=2) + "\n")
    try:
        with open(journal, encoding="utf-8") as f:
            avant = f.read()
    except OSError:
        avant = "# Journal de la veille\n"
    entete, _, suite = avant.partition("\n## ")
    ecrire(journal, entete.rstrip("\n") + "\n\n" + section + ("\n## " + suite if suite else ""))
    print(f"Bon : {len(nouveau['aides'])} aides.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

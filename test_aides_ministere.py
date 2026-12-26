"""Tests de l'import de la liste du ministère : python3 -I test_aides_ministere.py (sans réseau)"""

import contextlib
import csv
import io
import json
import os
import sys
import tempfile
import unittest

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)

import aides_ministere as m  # noqa: E402
import verifier  # noqa: E402

JOUR = "2026-12-26"
LUNDI = "2026-12-21"


def fiche(n, **autres):
    f = {
        "id": str(n), "titre": f"Aide nationale {n}", "promesse": f"Financez votre projet numéro {n}.",
        "porteurs": '[{"nom": "FranceAgrimer", "role": "diffuseur"}]', "programmes_parents": "",
        "url_source": f"https://www.franceagrimer.fr/aides/aide-{n}", "eligibilite_geographique": "PAYS-99100",
        "date_cloture": "", "date_mise_a_jour": "2026-11-30 10:51:45",
    }
    f.update(autres)
    return f


def fiches(n=70, **premiere):
    return [fiche(1, **premiere)] + [fiche(i) for i in range(2, n + 1)]


def nos_aides(n=10):
    return {
        "version": 1, "misAJourLe": "2026-12-06",
        "aides": [{
            "id": f"www-vendee-fr-aide-{i}", "titre": f"Aide de chez nous {i}", "organisme": "Département de la Vendée",
            "resume": "Une phrase.", "themes": ["eau"], "perimetre": {"niveau": "departement", "code": "85"},
            "dateLimite": None, "lien": f"https://www.vendee.fr/aide-{i}", "source": "https://www.vendee.fr/aides",
            "verifieLe": "2026-12-06",
        } for i in range(n)],
    }


def en_csv(lignes, sans=None):
    colonnes = [c for c in lignes[0] if c != sans]
    s = io.StringIO()
    w = csv.DictWriter(s, colonnes, extrasaction="ignore")
    w.writeheader()
    w.writerows(lignes)
    return s.getvalue().encode()


def passer(lignes, ancien=None, etat=None, donnees_du=LUNDI):
    return m.construire(ancien or nos_aides(), m.lire_csv(en_csv(lignes)), donnees_du, JOUR, etat)


def leurs(nouveau):
    return {a["id"]: a for a in nouveau["aides"] if a["id"].startswith("aides-agri-")}


class TestConversion(unittest.TestCase):
    def test_les_notres_restent_identiques_et_les_leurs_s_ajoutent(self):
        ancien = nos_aides()
        n, _ = passer(fiches(), ancien)
        self.assertEqual([a for a in n["aides"] if not a["id"].startswith("aides-agri-")], ancien["aides"])
        self.assertEqual(len(leurs(n)), 70)
        a = leurs(n)["aides-agri-1"]
        self.assertEqual(a["organisme"], "FranceAgriMer")
        self.assertEqual(a["source"], m.JEU)
        self.assertEqual(a["verifieLe"], "2026-11-30")
        self.assertTrue(a["resume"].endswith("Source : ministère de l'Agriculture, Aides Agri, liste du 21/12/2026."))
        self.assertEqual(n["sourceMinistere"]["licence"], "Licence Ouverte 2.0")

    def test_aide_close_ecartee_le_dernier_jour_reste(self):
        lignes = fiches()
        lignes[0]["date_cloture"] = "2026-12-25T00:00:00"
        lignes[1]["date_cloture"] = "2026-12-26T00:00:00"
        n, journal = passer(lignes)
        self.assertNotIn("aides-agri-1", leurs(n))
        self.assertEqual(leurs(n)["aides-agri-2"]["dateLimite"], "2026-12-26")
        self.assertIn("Pas reprise (close) : Aide nationale 1", journal)

    def test_sans_doublon(self):
        # Même page (www, barre finale) puis même titre au même endroit que chez nous.
        ancien = nos_aides()
        ancien["aides"][0].update(lien="https://franceagrimer.fr/aides/aide-1/")
        ancien["aides"][1].update(titre="AIDE nationale 2", perimetre={"niveau": "france"})
        n, _ = passer(fiches(), ancien)
        self.assertNotIn("aides-agri-1", leurs(n))
        self.assertNotIn("aides-agri-2", leurs(n))
        self.assertEqual(len(leurs(n)), 68)

    def test_doublon_connu_revient_quand_la_notre_part(self):
        lignes = fiches() + [fiche(2310)]
        ancien = nos_aides()
        self.assertIn("aides-agri-2310", leurs(passer(lignes, ancien)[0]))
        ancien["aides"][0]["id"] = m.MEMES_AIDES["2310"]
        self.assertNotIn("aides-agri-2310", leurs(passer(lignes, ancien)[0]))

    def test_regions(self):
        n, _ = passer(fiches(eligibilite_geographique="REG-52|REG-53|COM-977"))
        self.assertEqual(leurs(n)["aides-agri-1-r52"]["perimetre"], {"niveau": "region", "code": "52"})
        self.assertIn("aides-agri-1-r53", leurs(n))
        with self.assertRaises(m.Refus):
            passer(fiches(eligibilite_geographique="EPCI-123"))

    def test_plusieurs_fiches_sur_la_meme_page_font_une_entree(self):
        lignes = fiches()
        for f in lignes[:6]:
            f["url_source"] = "https://www.franceagrimer.fr/aides/programme"
            f["programmes_parents"] = "🇪🇺 PAC - FEAGA|Programme Opérationnel Fruits et Légumes"
        n, _ = passer(lignes)
        groupe = [a for a in leurs(n).values() if a["lien"].endswith("/programme")]
        self.assertEqual(len(groupe), 1)
        self.assertEqual(groupe[0]["titre"], "Programme Opérationnel Fruits et Légumes")
        for i in range(1, 7):
            self.assertIn(f"Aide nationale {i}", groupe[0]["resume"])

    def test_deuxieme_passage_sans_changement(self):
        un, _ = passer(fiches())
        deux, journal = passer(fiches(), un)
        self.assertEqual(un, deux)
        self.assertNotIn("Ajoutée", journal)


class TestPages(unittest.TestCase):
    def test_sans_date_gardee_tant_que_la_page_existe(self):
        etat = lambda u: {"https://www.franceagrimer.fr/aides/aide-1": "disparue",  # noqa: E731
                          "https://www.franceagrimer.fr/aides/aide-2": "muette"}.get(u, "presente")
        n, journal = passer(fiches(), etat=etat)
        self.assertNotIn("aides-agri-1", leurs(n))
        self.assertIn("aides-agri-2", leurs(n))
        self.assertIn("n'a pas répondu, aide gardée", journal)

    def test_beaucoup_de_pages_disparues_refuse(self):
        with self.assertRaises(m.Refus):
            passer(fiches(), etat=lambda u: "disparue")


class TestRefus(unittest.TestCase):
    def test_champ_manquant(self):
        for champ in m.OBLIGATOIRES:
            with self.assertRaises(m.Refus, msg=champ):
                passer(fiches(**{champ: " "}))

    def test_colonne_absente_et_ligne_coupee(self):
        with self.assertRaises(m.Refus):
            m.lire_csv(en_csv(fiches(), sans="date_cloture"))
        with self.assertRaises(m.Refus):
            m.lire_csv(en_csv(fiches())[:-60])
        with self.assertRaises(m.Refus):
            m.lire_csv(b"<html>erreur</html>")

    def test_lien_non_officiel(self):
        for lien in ("https://exemple.com/x", "https://msa.fr.exemple.com/x", "https://fauxmsa.fr/x",
                     "http://www.msa.fr/x", "https://www.msa.fr@exemple.com/x"):
            with self.assertRaises(m.Refus, msg=lien):
                passer(fiches(url_source=lien))

    def test_nombre_qui_chute(self):
        with self.assertRaises(m.Refus):
            passer(fiches(59))
        ancien, _ = passer(fiches(114))
        with self.assertRaises(m.Refus):
            passer(fiches(90), ancien)
        passer(fiches(100), ancien)

    def test_date_illisible_et_liste_trop_vieille(self):
        with self.assertRaises(m.Refus):
            passer(fiches(date_cloture="bientôt"))
        for jour in ("2026-10-01", "2027-01-04"):
            with self.assertRaises(m.Refus):
                passer(fiches(), donnees_du=jour)


class TestLigneDeCommande(unittest.TestCase):
    def test_un_refus_ne_touche_a_rien(self):
        with tempfile.TemporaryDirectory() as d:
            aides, journal, source = (os.path.join(d, n) for n in ("aides.json", "journal.md", "f.csv"))
            with open(aides, "w", encoding="utf-8") as f:
                json.dump(nos_aides(), f)
            with open(journal, "w", encoding="utf-8") as f:
                f.write("# Journal\n\nIntro.\n\n## 2026-12-06\n\n- Avant.\n")
            contenu = [open(p, encoding="utf-8").read() for p in (aides, journal)]
            aujourdhui = m.datetime.date.today().isoformat()
            args = ["--dossier", d, "--fichier", source, "--date", aujourdhui, "--sans-pages"]

            def lancer(lignes, *plus):
                with open(source, "wb") as f:
                    f.write(en_csv(lignes))
                with contextlib.redirect_stdout(io.StringIO()):
                    return m.main(args + list(plus))

            self.assertEqual(lancer(fiches(20)), 1)
            self.assertEqual(lancer(fiches(), "--essai"), 0)
            self.assertEqual([open(p, encoding="utf-8").read() for p in (aides, journal)], contenu)
            self.assertEqual(lancer(fiches()), 0)
            with open(aides, encoding="utf-8") as f:
                self.assertEqual(verifier.verifier_aides(json.load(f)), [])
            texte = open(journal, encoding="utf-8").read()
            self.assertLess(texte.index("liste du ministère"), texte.index("- Avant."))
            self.assertEqual(sorted(os.listdir(d)), ["aides.json", "f.csv", "journal.md"])


if __name__ == "__main__":
    unittest.main()

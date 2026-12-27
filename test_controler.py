"""Tests du contrôle quotidien des aides, sans réseau : python3 -I test_controler.py"""

import copy
import datetime
import json
import os
import sys
import tempfile
import unittest

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)

import aides_ministere as m  # noqa: E402
import controler as c  # noqa: E402
from test_aides_ministere import JOUR, LUNDI, en_csv, fiches, nos_aides, passer  # noqa: E402


def publie():
    """Une liste déjà publiée : 20 aides à nous et 70 du ministère."""
    n, _ = passer(fiches(), nos_aides(20))
    return n


class Controle(unittest.TestCase):
    def setUp(self):
        self.pub = publie()
        self.sites = m.verifier.sites_permis() | {"www.vendee.fr", "vendee.fr"}

    def passer(self, pub=None, etats=None, csv=None, donnees_du=LUNDI, jour=JOUR, local=None, defaut="presente"):
        etats = etats or {}

        def lire_publie():
            if isinstance(pub, Exception):
                raise pub
            return pub if isinstance(pub, bytes) else json.dumps(pub or self.pub).encode()

        def ministere():
            if isinstance(csv, Exception):
                raise csv
            return csv or en_csv(fiches()), donnees_du
        return c.controler(c.Monde(lire_publie, lambda urls: {u: etats.get(u, defaut) for u in urls}, ministere, jour), local or self.pub, self.sites)

    def test_bon_et_proposition_sans_changement(self):
        r, p = self.passer()
        self.assertEqual(r["etat"], "bon", r)
        self.assertEqual(set(r), {"quand", "etat", "resume", "details", "publiable", "reglable"})
        self.assertEqual(p.nouveau["aides"], self.pub["aides"])

    def test_relecture_en_retard_n_empeche_pas_de_publier(self):
        jour = (datetime.date.fromisoformat(JOUR) + datetime.timedelta(days=40)).isoformat()
        r, p = self.passer(jour=jour, donnees_du=jour)
        self.assertEqual((r["etat"], r["publiable"], r["reglable"]), ("probleme", True, False), r["resume"])

    def test_page_disparue(self):
        u = self.pub["aides"][-1]["lien"]
        r, p = self.passer(etats={u: "disparue"})
        self.assertEqual(r["etat"], "probleme")
        self.assertTrue(any(u in d for d in r["details"]))
        self.assertNotIn(u, [a["lien"] for a in p.nouveau["aides"]])

    def test_page_disparue_d_une_aide_datee_aussi(self):
        self.pub["aides"][-1]["dateLimite"] = "2027-06-30"
        u = self.pub["aides"][-1]["lien"]
        r, p = self.passer(etats={u: "disparue"})
        self.assertEqual(r["etat"], "probleme")
        self.assertNotIn(u, [a["lien"] for a in p.nouveau["aides"]])

    def test_source_disparue_dite_mais_l_aide_reste(self):
        a = self.pub["aides"][-1]
        r, p = self.passer(etats={a["source"]: "disparue"})
        self.assertTrue(any(a["source"] in d for d in r["details"]))
        self.assertIn(a["id"], [x["id"] for x in p.nouveau["aides"]])

    def test_une_page_en_panne_ne_retire_rien(self):
        u = self.pub["aides"][-1]["lien"]
        r, p = self.passer(etats={u: "muette"})
        self.assertEqual(r["etat"], "bon")
        self.assertIn("1 page n'a pas répondu", r["resume"])
        self.assertEqual(len(p.nouveau["aides"]), len(self.pub["aides"]))

    def test_beaucoup_de_pages_muettes_ou_disparues_c_est_le_reseau(self):
        for defaut in ("muette", "disparue"):
            r, p = self.passer(defaut=defaut)
            self.assertEqual(r["etat"], "pas-verifie", defaut)
            self.assertIsNone(p)

    def test_date_passee_dite_et_retiree(self):
        self.pub["aides"][-1]["dateLimite"] = "2026-12-25"
        r, p = self.passer()
        self.assertEqual(r["etat"], "bon")  # l'appli et le site la cachent déjà
        self.assertIn("1 aide close", r["resume"])
        self.assertNotIn(self.pub["aides"][-1]["id"], [a["id"] for a in p.nouveau["aides"]])

    def test_liste_publiee_fautive(self):
        for champ, valeur in (("lien", "https://arnaque.example/x"), ("dateLimite", "31/12/2026"), ("resume", "")):
            pub = copy.deepcopy(self.pub)
            pub["aides"][3][champ] = valeur
            self.assertEqual(self.passer(pub=pub)[0]["etat"], "probleme", champ)
        self.assertEqual(self.passer(pub=b"{coup")[0]["etat"], "probleme")

    def test_liste_publiee_amputee(self):
        pub = {**self.pub, "aides": self.pub["aides"][:50]}
        r, p = self.passer(pub=pub, local=self.pub)
        self.assertEqual(r["etat"], "probleme")
        self.assertIsNone(p)

    def test_pannes(self):
        self.assertEqual(self.passer(pub=OSError("x"))[0]["etat"], "pas-verifie")
        r, p = self.passer(csv=m.Refus("data.gouv.fr ne répond pas"))
        self.assertEqual(r["etat"], "pas-verifie")
        self.assertIsNone(p)

    def test_ministere_qui_change_trop(self):
        for csv in (en_csv(fiches(35)), en_csv(fiches(), sans="url_source"), en_csv(fiches())[:3000]):
            r, p = self.passer(csv=csv)
            self.assertEqual(r["etat"], "probleme")
            self.assertIsNone(p)
        lignes = fiches()
        for f in lignes[:30]:
            f["titre"] += " (nouveau)"
        r, p = self.passer(csv=en_csv(lignes))
        self.assertIsNone(p)
        self.assertIn("changent", " ".join(r["details"]))
        r, p = self.passer(csv=en_csv(fiches(120)))
        self.assertIsNone(p)

    def test_la_date_de_la_liste_ne_compte_pas_comme_un_changement(self):
        r, p = self.passer(donnees_du="2026-12-25")
        self.assertIsNotNone(p)
        self.assertEqual(p.changements, [])

    def test_liste_du_ministere_en_retard(self):
        r, p = self.passer(jour="2027-01-12", donnees_du="2027-01-11")
        self.assertEqual(r["etat"], "probleme")
        self.assertIn("ministère", r["resume"])
        self.assertIsNotNone(p)

    def test_relecture_arretee(self):
        r, _ = self.passer(jour="2027-01-15", donnees_du=LUNDI)
        self.assertEqual(r["etat"], "probleme")
        self.assertIn("relues", r["resume"])

    def test_proposition_ecrite_puis_effacee_apres_un_refus(self):
        with tempfile.TemporaryDirectory() as d:
            r, p = self.passer(etats={self.pub["aides"][-1]["lien"]: "disparue"})
            c.ecrire_proposition(d, p, r)
            self.assertEqual(sorted(os.listdir(d)), ["aides-avant.json", "aides.json", "differences.md"])
            with open(os.path.join(d, "aides-avant.json"), encoding="utf-8") as f:
                self.assertEqual(json.load(f), self.pub)
            r, p = self.passer(csv=en_csv(fiches(35)))
            c.ecrire_proposition(d, p, r)
            self.assertEqual(os.listdir(d), ["differences.md"])

    def test_jamais_plus_vieux(self):
        r, p = self.passer(jour="2026-12-20")
        self.assertIsNone(p)
        self.assertNotEqual(r["etat"], "bon")


class Pages(unittest.TestCase):
    def test_page_introuvable_qui_repond_200(self):
        self.assertTrue(c.introuvable(b"<html><title>Page introuvable | R\xc3\xa9gion</title>"))
        self.assertTrue(c.introuvable(b"<title>404 - Not found</title>"))
        self.assertFalse(c.introuvable("<title>Aide 404 bovins</title><p>page introuvable".encode()))

    def test_un_site_en_panne_n_est_pas_martele(self):
        appels = []

        def lire(url):
            appels.append(url)
            return "muette"
        r = c.voir_pages([f"https://a.fr/{i}" for i in range(10)] + ["https://b.fr/1"], lire, pause=0)
        self.assertEqual(set(r.values()), {"muette"})
        self.assertLessEqual(sum("a.fr" in u for u in appels), 6)

    def test_une_disparition_est_verifiee_deux_fois(self):
        reponses = iter(["disparue", "presente"])
        self.assertEqual(c.voir_pages(["https://a.fr/1"], lambda u: next(reponses), pause=0), {"https://a.fr/1": "presente"})


if __name__ == "__main__":
    unittest.main()

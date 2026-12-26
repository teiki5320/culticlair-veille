"""Tests du vérificateur de la veille Culticlair : python3 -I test_verifier.py"""

import copy
import json
import os
import subprocess
import sys
import tempfile
import unittest

# Avec -I, Python n'ajoute pas le dossier du script : on l'ajoute ici, pour trouver verifier.py (et lui seul).
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)

import verifier  # noqa: E402


def aide(n, **autres):
    a = {
        "id": f"exemple-gouv-fr-aide-{n}",
        "titre": f"Aide {n}",
        "organisme": "Région Pays de la Loire",
        "resume": "Ce que l'aide finance, en une phrase.",
        "themes": ["eau"],
        "perimetre": {"niveau": "region", "code": "52"},
        "dateLimite": None,
        "lien": f"https://exemple.gouv.fr/aide-{n}",
        "source": f"https://exemple.gouv.fr/aide-{n}",
        "verifieLe": "2026-12-05",
    }
    a.update(autres)
    return a


def fichier(n=4):
    return {"version": 1, "misAJourLe": "2026-12-05", "aides": [aide(i) for i in range(n)]}


def regles():
    return {
        "version": 1,
        "misAJourLe": "2026-12-05",
        "regles": [
            {
                "id": "msa-jeune-agriculteur",
                "titre": "Exonération jeune agriculteur",
                "organisme": "MSA",
                "resume": "Moins de cotisations les premières années.",
                "conditions": {"ageInstallationMax": 40},
                "lien": "https://www.msa.fr/x",
                "source": "https://www.msa.fr/x",
                "verifieLe": "2026-12-05",
            }
        ],
    }


class TestAides(unittest.TestCase):
    def test_fichier_correct_accepte(self):
        self.assertEqual(verifier.verifier_aides(fichier()), [])

    def test_version_2_refusee(self):
        f = fichier()
        f["version"] = 2
        self.assertTrue(verifier.verifier_aides(f))

    def test_lien_http_refuse(self):
        f = fichier()
        f["aides"][1]["lien"] = "http://exemple.gouv.fr/aide-1"
        erreurs = verifier.verifier_aides(f)
        self.assertTrue(any("https" in e for e in erreurs), erreurs)

    def test_id_en_double_refuse(self):
        f = fichier()
        f["aides"][2]["id"] = f["aides"][0]["id"]
        self.assertTrue(verifier.verifier_aides(f))

    def test_champs_et_valeurs(self):
        for changer in [
            lambda a: a.pop("resume"),
            lambda a: a.update(themes=["inconnu"]),
            lambda a: a.update(themes=[]),
            lambda a: a.update(perimetre={"niveau": "departement"}),
            lambda a: a.update(perimetre={"niveau": "commune", "code": "85191"}),
            lambda a: a.update(dateLimite="2026-02-30"),
            lambda a: a.update(verifieLe="hier"),
            lambda a: a.update(titre="  "),
        ]:
            f = fichier()
            changer(f["aides"][0])
            self.assertTrue(verifier.verifier_aides(f), f["aides"][0])

    def test_liste_qui_perd_plus_de_15_pour_cent_refusee(self):
        ancien = fichier(100)
        self.assertTrue(verifier.verifier_aides(fichier(84), ancien))
        self.assertEqual(verifier.verifier_aides(fichier(85), ancien), [])
        # Petite liste : deux aides de moins passent, trois non.
        self.assertEqual(verifier.verifier_aides(fichier(8), fichier(10)), [])
        self.assertTrue(verifier.verifier_aides(fichier(7), fichier(10)))

    def test_des_ids_tous_changes_ne_passent_pas_pour_une_liste_stable(self):
        autre = fichier(10)
        for a in autre["aides"]:
            a["id"] += "-bis"
        self.assertTrue(verifier.verifier_aides(autre, fichier(10)))

    def test_aides_closes_peuvent_partir(self):
        ancien = fichier(10)
        for a in ancien["aides"][4:]:
            a["dateLimite"] = "2026-12-04"  # la veille du nouveau fichier
        self.assertEqual(verifier.verifier_aides(fichier(4), ancien), [])

    def test_site_non_officiel_refuse(self):
        sites = verifier.sites_permis()
        self.assertEqual(verifier.verifier_aides(fichier(), sites=sites), [])
        for faux in ("https://exemple-gouv.fr/x", "https://gouv.fr.exemple.com/x", "https://aides.exemple.org/x"):
            f = fichier()
            f["aides"][0]["lien"] = faux
            self.assertTrue(verifier.verifier_aides(f, sites=sites), faux)

    def test_liste_vide_refusee(self):
        self.assertTrue(verifier.verifier_aides(fichier(0)))
        self.assertTrue(verifier.verifier_aides(fichier(0), fichier(3)))


class TestRegles(unittest.TestCase):
    def test_regles_correctes(self):
        self.assertEqual(verifier.verifier_regles(regles()), [])

    def test_regles_refusees(self):
        for changer in [
            lambda r: r.update(organisme="URSSAF"),
            lambda r: r.update(conditions={"age": 40}),
            lambda r: r.update(conditions={"bio": "oui"}),
            lambda r: r.update(conditions={"ageInstallationMax": True}),
            lambda r: r.update(source="http://www.msa.fr/x"),
            lambda r: r.update(montantTexte=12),
        ]:
            f = regles()
            changer(f["regles"][0])
            self.assertTrue(verifier.verifier_regles(f), f["regles"][0])


class TestLigneDeCommande(unittest.TestCase):
    def lancer(self, *args):
        return subprocess.run(
            [sys.executable, "-I", os.path.join(ICI, "verifier.py"), *args], capture_output=True, text=True
        )

    def test_codes_de_sortie(self):
        with tempfile.TemporaryDirectory() as d:
            bon = os.path.join(d, "aides.json")
            ancien = os.path.join(d, "ancien.json")
            mauvais = os.path.join(d, "mauvais.json")
            with open(bon, "w", encoding="utf-8") as f:
                json.dump(fichier(4), f)
            with open(ancien, "w", encoding="utf-8") as f:
                json.dump(fichier(10), f)
            with open(mauvais, "w", encoding="utf-8") as f:
                f.write("<html>404</html>")
            self.assertEqual(self.lancer(bon).returncode, 0)
            r = self.lancer(bon, ancien)
            self.assertEqual(r.returncode, 1)
            self.assertIn("encore ouvertes", r.stdout + r.stderr)
            self.assertEqual(self.lancer(mauvais).returncode, 1)
            regl = os.path.join(d, "regles.json")
            with open(regl, "w", encoding="utf-8") as f:
                json.dump(regles(), f)
            self.assertEqual(self.lancer("--regles", regl).returncode, 0)


if __name__ == "__main__":
    unittest.main()

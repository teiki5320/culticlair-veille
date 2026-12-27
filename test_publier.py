"""Tests de la mise en ligne des aides, sans réseau, sur un faux GitHub : python3 -I test_publier.py"""

import copy
import json
import os
import subprocess
import sys
import tempfile
import unittest

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)

import aides_ministere as m  # noqa: E402
import publier as p  # noqa: E402
from test_controler import publie  # noqa: E402


def sh(*a):
    subprocess.run(a, check=True, capture_output=True)


class Publier(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.github, self.repo, self.dossier = (os.path.join(self.t.name, x) for x in ("github.git", "repo", "prop"))
        self.sites = m.verifier.sites_permis() | {"www.vendee.fr", "vendee.fr"}
        self.avant = publie()
        self.nouveau = copy.deepcopy(self.avant)
        self.jour = self.nouveau["misAJourLe"]
        self.nouveau["aides"][0]["titre"] = "Titre corrigé"
        sh("git", "init", "-q", "--bare", "-b", "main", self.github)
        sh("git", "clone", "-q", self.github, self.repo)
        for k, v in (("user.name", "Essai"), ("user.email", "essai@example.com"), ("commit.gpgsign", "false")):
            sh("git", "-C", self.repo, "config", k, v)
        self.ecrire(self.repo, "aides.json", self.avant)
        with open(os.path.join(self.repo, "journal.md"), "w") as f:
            f.write("# Journal\n\n## 2026-01-01 — ancien\n")
        sh("git", "-C", self.repo, "add", ".")
        sh("git", "-C", self.repo, "commit", "-q", "-m", "départ")
        sh("git", "-C", self.repo, "push", "-q", "-u", "origin", "main")
        os.mkdir(self.dossier)
        self.ecrire(self.dossier, "aides-avant.json", self.avant)

    def ecrire(self, dossier, nom, x):
        with open(os.path.join(dossier, nom), "w") as f:
            json.dump(x, f, ensure_ascii=False, indent=2)

    def github_a(self, nom="aides.json"):
        return subprocess.run(["git", "-C", self.github, "show", f"main:{nom}"], check=True, capture_output=True).stdout

    def passer(self, en_ligne=None, jour=None):
        self.ecrire(self.dossier, "aides.json", self.nouveau)
        return p.publier(self.repo, self.dossier, jour or self.jour, en_ligne or self.github_a, self.sites, attente=0, pause=0)

    def rien_parti(self):
        self.assertEqual(json.loads(self.github_a()), self.avant)

    def test_met_en_ligne_et_relit(self):
        r = self.passer()
        self.assertEqual((r["publie"], r["etat"]), (True, "bon"), r)
        self.assertEqual(json.loads(self.github_a()), self.nouveau)
        self.assertIn("Titre corrigé", self.github_a("journal.md").decode())
        self.assertIn("## 2026-01-01", self.github_a("journal.md").decode())

    def test_rien_a_changer(self):
        self.nouveau = copy.deepcopy(self.avant)
        self.assertFalse(self.passer()["publie"])
        self.rien_parti()

    def test_refus(self):
        with self.assertRaises(m.Refus):
            self.passer(jour="2030-01-01")
        self.nouveau["aides"][0]["lien"] = "https://inconnu.example/x"
        with self.assertRaises(m.Refus):
            self.passer()
        self.rien_parti()

    def test_trop_de_changements(self):
        for a in self.nouveau["aides"]:
            a["titre"] += " bis"
        with self.assertRaises(m.Refus):
            self.passer()
        self.rien_parti()

    def test_travail_en_cours_garde(self):
        with open(os.path.join(self.repo, "note.txt"), "w") as f:
            f.write("à garder")
        with self.assertRaises(m.Refus):
            self.passer()
        self.assertTrue(os.path.exists(os.path.join(self.repo, "note.txt")))
        self.rien_parti()

    def test_liste_en_ligne_differente(self):
        with self.assertRaises(m.Refus):
            self.passer(en_ligne=lambda: b'{"aides": []}')
        self.rien_parti()

    def test_envoi_impossible_remet_tout(self):
        sh("git", "-C", self.repo, "remote", "set-url", "--push", "origin", "/nulle/part")
        with self.assertRaises(m.Refus):
            self.passer()
        with open(os.path.join(self.repo, "aides.json")) as f:
            self.assertEqual(json.load(f), self.avant)
        etat = subprocess.run(["git", "-C", self.repo, "status", "--porcelain"], capture_output=True, text=True, check=True).stdout
        self.assertEqual(etat, "")

    def test_en_ligne_abimee_revient_en_arriere(self):
        lectures = []

        def en_ligne():
            lectures.append(1)
            return json.dumps(self.avant).encode() if len(lectures) == 1 else b'{"aides": [{"ti'
        r = self.passer(en_ligne=en_ligne)
        self.assertEqual((r["publie"], r["etat"]), (False, "probleme"), r)
        self.rien_parti()

    def test_en_ligne_pas_encore_a_jour(self):
        r = self.passer(en_ligne=lambda: json.dumps(self.avant).encode())
        self.assertEqual((r["publie"], r["etat"]), (True, "pas-verifie"), r)


if __name__ == "__main__":
    unittest.main()

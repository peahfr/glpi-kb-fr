"""Tests hors ligne : export, rendus et connecteurs (faux serveurs en mémoire).

Lancer : python -m unittest discover -s tests -v
"""
from __future__ import annotations

import argparse
import contextlib
import io
import os
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest import mock

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import kb  # noqa: E402
from connecteurs import base, pousser  # noqa: E402
import faux_serveurs as fs  # noqa: E402

FICHES = kb.charger_fiches()
assert kb.verifier(FICHES, afficher=False) == 0, "le lint doit passer avant les tests"
# Échantillon représentatif : un peu de chaque domaine, catégories à plusieurs niveaux
ECHANTILLON = [f for f in FICHES if f.prefixe in ("UTIL", "LIN", "K8S", "AZ", "SEC")]


def args(cible, **kw):
    d = dict(cible=cible, dry_run=False, domaine=None, brouillon=False, prefixe_niveau=False, entite=0, insecure=False)
    d.update(kw)
    return argparse.Namespace(**d)


class Socle(unittest.TestCase):
    serveur_cls = None
    env: dict = {}

    def setUp(self):
        self.srv = self.serveur_cls()
        fs.FausseSession.serveur = self.srv
        self.patches = [mock.patch.object(base, "FABRIQUE_SESSION", fs.FausseSession),
                        mock.patch.dict(os.environ, self.env, clear=False)]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in reversed(self.patches):
            p.stop()

    def pousser(self, **kw):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            pousser(ECHANTILLON, args(self.cible, **kw))
        return sortie.getvalue()

    def verifier_idempotence(self, nb_articles):
        sortie1 = self.pousser()
        self.assertIn(f"✓ {len(ECHANTILLON)} créées, 0 mises à jour", sortie1)
        self.assertEqual(nb_articles(), len(ECHANTILLON))
        sortie2 = self.pousser()
        self.assertIn(f"✓ 0 créées, {len(ECHANTILLON)} mises à jour", sortie2)
        self.assertEqual(nb_articles(), len(ECHANTILLON), "aucun doublon au second passage")

    def verifier_simulation(self):
        sortie = self.pousser(dry_run=True)
        self.assertIn("(simulation)", sortie)
        self.assertEqual(self.srv.ecritures(), [], "la simulation ne doit rien écrire")


class TestRendus(unittest.TestCase):
    def test_xhtml_confluence_bien_forme(self):
        for f in FICHES:
            contenu = kb.rendu_confluence(f)
            doc = ('<racine xmlns:ac="http://atlassian.com/content" xmlns:ri="http://atlassian.com/resource">'
                   + contenu + "</racine>")
            try:
                ET.fromstring(doc)
            except ET.ParseError as exc:
                self.fail(f"{f.id} : XHTML invalide pour Confluence ({exc})")
            self.assertNotIn("<pre><code", contenu, f"{f.id} : bloc de code non converti en macro")

    def test_resume_et_etiquettes(self):
        for f in FICHES:
            r = kb.resume(f)
            self.assertTrue(0 < len(r) <= 250, f.id)
            self.assertNotIn("\n", r)
            for e in kb.etiquettes(f):
                self.assertRegex(e, r"^[a-z0-9-]+$")

    def test_exports(self):
        with contextlib.redirect_stdout(io.StringIO()):
            kb.construire(FICHES, prefixe_niveau=False)
        for nom in ("categories.csv", "glpi-kb-fr.csv", "kb-generique.csv", "glpi-kb-fr.jsonl",
                    "glpi-kb-fr-markdown.zip", "glpi-kb-fr-html.zip"):
            self.assertTrue((kb.DIST_DIR / nom).stat().st_size > 1000, nom)
        import csv
        with open(kb.DIST_DIR / "kb-generique.csv", encoding="utf-8-sig", newline="") as fh:
            lignes = list(csv.DictReader(fh))
        self.assertEqual(len(lignes), len(FICHES))
        self.assertTrue(all(l["contenu_html"] and l["resume"] and l["categorie"] for l in lignes))


class TestSelecteurEtListes(unittest.TestCase):
    def test_liste_apres_paragraphe(self):
        html = kb.rendu_html(next(f for f in FICHES if f.id == "FW-002"))
        self.assertIn("<ul>", html.split("Lire la capture")[1][:40])
        self.assertEqual(kb.preparer_markdown("```\nA\n- pas une liste\n```"), "```\nA\n- pas une liste\n```")

    def test_selecteur_contient_toutes_les_fiches(self):
        import json, re
        with contextlib.redirect_stdout(io.StringIO()):
            kb.construire(FICHES, prefixe_niveau=False)
        page = (kb.DIST_DIR / "glpi-kb-fr-selecteur.html").read_text(encoding="utf-8")
        brut = re.search(r'<script type="application/json" id="kb-data">(.*?)</script>', page, re.S).group(1)
        donnees = json.loads(brut)
        self.assertEqual({f["id"] for f in donnees["fiches"]}, {f.id for f in FICHES})
        self.assertNotIn("__KB_DATA__", page)


class TestGlpi(Socle):
    serveur_cls, cible = fs.FauxGlpi, "glpi"
    env = {"GLPI_URL": "https://glpi.test", "GLPI_APP_TOKEN": "app", "GLPI_USER_TOKEN": "user"}

    def test_import_idempotent(self):
        self.verifier_idempotence(lambda: len(self.srv.articles))
        self.assertEqual(len(self.srv.liens), len(ECHANTILLON))
        self.assertEqual(len(self.srv.cibles), len(ECHANTILLON), "chaque article doit être publié (cible entité)")
        noms = {self.srv._completename(i) for i in self.srv.cats}
        self.assertEqual(len(noms), len(self.srv.cats), "pas de catégorie en double malgré l'encodage HTML")

    def test_selection_et_niveau(self):
        import json, tempfile
        ids = [f.id for f in ECHANTILLON[:3]]
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
            json.dump({"format": "glpi-kb-fr-selection", "ids": ids + ["XXX-999"]}, fh)
        sortie = self.pousser(selection=fh.name)
        self.assertIn("✓ 3 créées", sortie)
        self.assertIn("inconnu", sortie)
        srv = fs.FauxGlpi(); fs.FausseSession.serveur = srv; self.srv = srv
        sortie = self.pousser(niveau=["N1"])
        self.assertEqual(len(srv.articles), sum(1 for f in ECHANTILLON if f.meta["niveau"] == "N1"))

    def test_brouillon_sans_cible(self):
        self.pousser(brouillon=True)
        self.assertEqual(self.srv.cibles, [])

    def test_simulation(self):
        self.verifier_simulation()


class TestConfluenceCloud(Socle):
    serveur_cls, cible = fs.FauxConfluence, "confluence"
    env = {"CONFLUENCE_URL": "https://acme.atlassian.net/wiki", "CONFLUENCE_SPACE": "KB",
           "CONFLUENCE_EMAIL": "admin@acme.fr", "CONFLUENCE_TOKEN": "tok", "CONFLUENCE_PAT": ""}

    def articles(self):
        return sum(1 for p in self.srv.pages.values() if p["title"] in {f.titre for f in ECHANTILLON})

    def test_import_idempotent_et_pagination(self):
        self.verifier_idempotence(self.articles)
        self.assertGreater(len(self.srv.pages), fs.FauxConfluence.PAGE, "la pagination doit être exercée")
        titres = [p["title"] for p in self.srv.pages.values()]
        self.assertEqual(len(titres), len(set(titres)))
        racine = next(p for p in self.srv.pages.values() if p["title"] == "Base de connaissances IT (glpi-kb-fr)")
        self.assertEqual(racine["parentId"], "1", "la racine est créée sous l'accueil de l'espace")
        page = next(p for p in self.srv.pages.values() if p["title"] == ECHANTILLON[0].titre)
        self.assertEqual(page["version"], 2, "la mise à jour incrémente la version")
        self.assertIn('ac:name="code"', "".join(p["body"] for p in self.srv.pages.values()))
        self.assertTrue(any("glpi-kb-fr" in l for l in self.srv.labels.values()))

    def test_brouillon(self):
        self.pousser(brouillon=True)
        page = next(p for p in self.srv.pages.values() if p["title"] == ECHANTILLON[0].titre)
        self.assertEqual(page["status"], "draft")

    def test_simulation(self):
        self.verifier_simulation()


class TestConfluenceDataCenter(TestConfluenceCloud):
    env = {"CONFLUENCE_URL": "https://confluence.acme.local", "CONFLUENCE_SPACE": "KB",
           "CONFLUENCE_PAT": "pat", "CONFLUENCE_EMAIL": "", "CONFLUENCE_TOKEN": ""}

    def test_api_v1_utilisee(self):
        self.pousser()
        self.assertTrue(all(not c.startswith("/api/v2") for _, c in self.srv.appels))


class TestServiceNow(Socle):
    serveur_cls, cible = fs.FauxServiceNow, "servicenow"
    env = {"SN_INSTANCE": "https://acme.service-now.com", "SN_USER": "integration", "SN_PASSWORD": "secret", "SN_KB": "IT"}

    def test_import_idempotent(self):
        self.verifier_idempotence(lambda: len(self.srv.tables["kb_knowledge"]))
        art = self.srv.tables["kb_knowledge"][0]
        self.assertEqual(art["workflow_state"], "published")
        self.assertEqual(art["kb_knowledge_base"], fs.FauxServiceNow.KB)
        self.assertIn(art["kb_category"], {c["sys_id"] for c in self.srv.tables["kb_category"]})
        sous = [c for c in self.srv.tables["kb_category"] if c["parent_table"] == "kb_category"]
        self.assertTrue(sous, "les sous-catégories sont rattachées à leur parent")

    def test_simulation(self):
        self.verifier_simulation()


class TestZendesk(Socle):
    serveur_cls, cible = fs.FauxZendesk, "zendesk"
    env = {"ZENDESK_URL": "https://acme.zendesk.com", "ZENDESK_EMAIL": "agent@acme.fr", "ZENDESK_TOKEN": "zdtoken"}

    def test_import_idempotent(self):
        self.verifier_idempotence(lambda: len(self.srv.articles))
        a = next(iter(self.srv.articles.values()))
        self.assertEqual((a["permission_group_id"], a["user_segment_id"], a["notify"], a["draft"]), (42, None, False, False))
        self.assertEqual(len({c["name"] for c in self.srv.cats.values()}), 5, "une catégorie Zendesk par domaine")

    def test_simulation(self):
        self.verifier_simulation()


class TestFreshservice(Socle):
    serveur_cls, cible = fs.FauxFreshservice, "freshservice"
    env = {"FRESHSERVICE_URL": "https://acme.freshservice.com", "FRESHSERVICE_API_KEY": "fskey"}

    def test_import_idempotent(self):
        self.verifier_idempotence(lambda: len(self.srv.articles))
        a = next(iter(self.srv.articles.values()))
        self.assertEqual((a["status"], a["article_type"]), (2, 1))
        self.assertTrue(all(d["visibility"] == 3 for d in self.srv.dossiers.values()))

    def test_simulation(self):
        self.verifier_simulation()


class TestItop(Socle):
    serveur_cls, cible = fs.FauxItop, "itop"
    env = {"ITOP_URL": "https://itop.acme.local", "ITOP_TOKEN": "itoken"}

    def test_import_idempotent(self):
        self.verifier_idempotence(lambda: len(self.srv.objets["FAQ"]))
        faq = next(iter(self.srv.objets["FAQ"].values()))
        self.assertTrue(faq["summary"] and faq["description"].startswith("<") and faq["key_words"])
        self.assertTrue(all(" / " in c["name"] or c["name"] for c in self.srv.objets["FAQCategory"].values()))

    def test_simulation(self):
        self.verifier_simulation()


if __name__ == "__main__":
    unittest.main()

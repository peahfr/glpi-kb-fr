"""GLPI — API REST v1 (apirest.php)."""
from __future__ import annotations

import html

from .base import Client, Connecteur


class Glpi(Connecteur):
    nom = "GLPI"
    variables = [
        ("GLPI_URL", "URL de GLPI, ex. https://glpi.entreprise.local", True),
        ("GLPI_APP_TOKEN", "App-Token du client API", True),
        ("GLPI_USER_TOKEN", "jeton d'API du compte de service", True),
    ]

    def ouvrir(self):
        self.c = Client(self.env("GLPI_URL") + "/apirest.php", entetes={"App-Token": self.env("GLPI_APP_TOKEN"),
                                                                        "Content-Type": "application/json"},
                        verify=self.verify)
        jeton = self.c.json("GET", "/initSession", headers={"Authorization": f"user_token {self.env('GLPI_USER_TOKEN')}"})
        self.c.s.headers["Session-Token"] = jeton["session_token"]

    def fermer(self):
        try:
            self.c.req("GET", "/killSession")
        except Exception:  # noqa: BLE001
            pass

    def _lister(self, itemtype: str) -> list[dict]:
        resultat, debut, pas = [], 0, 500
        while True:
            r = self.c.req("GET", f"/{itemtype}", ok=(200, 206, 400),
                           params={"range": f"{debut}-{debut + pas - 1}", "expand_dropdowns": "false"})
            if r.status_code == 400:      # plage hors limites : liste vide
                break
            lot = r.json()
            resultat.extend(lot)
            if r.status_code == 200 or len(lot) < pas:
                break
            debut += pas
        return resultat

    def _creer(self, itemtype: str, data: dict) -> int:
        corps = self.c.json("POST", f"/{itemtype}", json={"input": data})
        return int(corps["id"] if isinstance(corps, dict) else corps[0]["id"])

    def preparer_categories(self, chemins, feuilles):
        # GLPI 10 peut renvoyer les textes encodés en HTML (&#62;) : on décode pour comparer
        existantes = {html.unescape(c.get("completename") or ""): c["id"] for c in self._lister("KnowbaseItemCategory")}
        for chemin in chemins:
            if chemin in existantes:
                continue
            parties = chemin.split(" > ")
            parent = existantes.get(" > ".join(parties[:-1]), 0) if len(parties) > 1 else 0
            print(f"  + catégorie {chemin}")
            existantes[chemin] = -1 if self.simulation else self._creer(
                "KnowbaseItemCategory", {"name": parties[-1], "knowbaseitemcategories_id": parent, "is_recursive": 1})
        return existantes

    def articles_existants(self, categories):
        return {a.get("name") or "": a["id"] for a in self._lister("KnowbaseItem")}

    def _donnees(self, fiche, titre):
        from kb import rendu_html
        return {"name": titre, "answer": rendu_html(fiche), "is_faq": 1 if fiche.meta["faq"] else 0}

    def creer(self, fiche, titre, categorie):
        kid = self._creer("KnowbaseItem", self._donnees(fiche, titre))
        self._creer("KnowbaseItem_KnowbaseItemCategory", {"knowbaseitems_id": kid, "knowbaseitemcategories_id": categorie})
        if not self.brouillon:   # sans cible, l'article reste « non publié »
            self._creer("Entity_KnowbaseItem", {"knowbaseitems_id": kid, "entities_id": self.args.entite, "is_recursive": 1})

    def mettre_a_jour(self, ref, fiche, titre, categorie):
        self.c.req("PUT", f"/KnowbaseItem/{ref}", json={"input": self._donnees(fiche, titre)})

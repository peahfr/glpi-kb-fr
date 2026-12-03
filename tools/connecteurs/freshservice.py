"""Freshservice — Solutions (catégories, dossiers, articles), API v2."""
from __future__ import annotations

from .base import Client, Connecteur

SEPARATEUR = " › "


class Freshservice(Connecteur):
    nom = "Freshservice"
    variables = [
        ("FRESHSERVICE_URL", "URL du compte, ex. https://entreprise.freshservice.com", True),
        ("FRESHSERVICE_API_KEY", "clé d'API d'un agent ayant les droits sur les solutions", True),
        ("FRESHSERVICE_VISIBILITE", "visibilité des dossiers : 1 tous, 2 utilisateurs connectés, 3 agents (défaut)", False),
    ]

    def ouvrir(self):
        self.c = Client(self.env("FRESHSERVICE_URL") + "/api/v2", auth=(self.env("FRESHSERVICE_API_KEY"), "X"),
                        entetes={"Content-Type": "application/json"}, verify=self.verify)
        self.visibilite = int(self.env("FRESHSERVICE_VISIBILITE", "3"))

    def _tout(self, chemin: str, cle: str, **params) -> list[dict]:
        resultat, page = [], 1
        while True:
            lot = self.c.json("GET", chemin, params={**params, "page": page, "per_page": 100}).get(cle, [])
            resultat.extend(lot)
            if len(lot) < 100:
                return resultat
            page += 1

    def preparer_categories(self, chemins, feuilles):
        cats = {c["name"]: c["id"] for c in self._tout("/solutions/categories", "categories")}
        refs: dict[str, object] = {}
        dossiers_par_cat: dict[object, dict[str, object]] = {}
        for chemin in sorted(feuilles):
            parties = chemin.split(" > ")
            racine = parties[0]
            if racine not in cats:
                print(f"  + catégorie {racine}")
                cats[racine] = -1 if self.simulation else self.c.json(
                    "POST", "/solutions/categories", json={"name": racine, "description": "glpi-kb-fr"})["category"]["id"]
            cid = cats[racine]
            if cid not in dossiers_par_cat:
                dossiers_par_cat[cid] = {} if cid == -1 else {
                    d["name"]: d["id"] for d in self._tout("/solutions/folders", "folders", category_id=cid)}
            nom = SEPARATEUR.join(parties[1:]) or racine
            if nom not in dossiers_par_cat[cid]:
                print(f"  + dossier {racine}{SEPARATEUR}{nom}")
                dossiers_par_cat[cid][nom] = -1 if self.simulation else self.c.json(
                    "POST", "/solutions/folders",
                    json={"name": nom, "category_id": cid, "visibility": self.visibilite})["folder"]["id"]
            refs[chemin] = dossiers_par_cat[cid][nom]
        return refs

    def articles_existants(self, categories):
        existants: dict[str, object] = {}
        for dossier in set(categories.values()):
            if dossier != -1:
                for a in self._tout("/solutions/articles", "articles", folder_id=dossier):
                    existants[a["title"]] = a["id"]
        return existants

    def _donnees(self, fiche, titre, dossier):
        from kb import etiquettes, rendu_html
        return {"title": titre, "description": rendu_html(fiche), "folder_id": dossier,
                "keywords": [str(k) for k in fiche.meta["mots_cles"]][:20], "tags": etiquettes(fiche)}

    def creer(self, fiche, titre, categorie):
        d = self._donnees(fiche, titre, categorie)
        d.update({"article_type": 1, "status": 1 if self.brouillon else 2})   # 1 permanent ; statut 1 brouillon / 2 publié
        self.c.req("POST", "/solutions/articles", json=d)

    def mettre_a_jour(self, ref, fiche, titre, categorie):
        self.c.req("PUT", f"/solutions/articles/{ref}", json=self._donnees(fiche, titre, categorie))

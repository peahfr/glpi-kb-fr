"""Zendesk Guide (Help Center) — catégories, sections, articles."""
from __future__ import annotations

from .base import Client, Connecteur

SEPARATEUR = " › "


class Zendesk(Connecteur):
    nom = "Zendesk Guide"
    variables = [
        ("ZENDESK_URL", "URL du compte, ex. https://entreprise.zendesk.com", True),
        ("ZENDESK_EMAIL", "adresse de l'agent (Guide manager)", True),
        ("ZENDESK_TOKEN", "jeton d'API Zendesk", True),
        ("ZENDESK_LOCALE", "langue des articles (défaut : fr)", False),
        ("ZENDESK_PERMISSION_GROUP_ID", "groupe de gestion (défaut : le premier groupe trouvé)", False),
        ("ZENDESK_USER_SEGMENT_ID", "segment de lecteurs (défaut : aucun = visible par tous)", False),
    ]

    def ouvrir(self):
        self.c = Client(self.env("ZENDESK_URL") + "/api/v2",
                        auth=(f"{self.env('ZENDESK_EMAIL')}/token", self.env("ZENDESK_TOKEN")),
                        entetes={"Content-Type": "application/json"}, verify=self.verify)
        self.loc = self.env("ZENDESK_LOCALE", "fr")
        groupe = self.env("ZENDESK_PERMISSION_GROUP_ID")
        if not groupe:
            groupes = self.c.json("GET", "/guide/permission_groups.json").get("permission_groups", [])
            groupe = groupes[0]["id"] if groupes else None
        self.groupe = int(groupe) if groupe else None
        segment = self.env("ZENDESK_USER_SEGMENT_ID")
        self.segment = int(segment) if segment else None

    def _tout(self, chemin: str, cle: str) -> list[dict]:
        resultat, url, params = [], chemin, {"per_page": 100}
        while url:
            d = self.c.json("GET", url, params=params)
            resultat.extend(d.get(cle, []))
            url, params = d.get("next_page"), None
        return resultat

    def preparer_categories(self, chemins, feuilles):
        cats = {c["name"]: c["id"] for c in self._tout(f"/help_center/{self.loc}/categories.json", "categories")}
        secs = {(s["category_id"], s["name"]): s["id"]
                for s in self._tout(f"/help_center/{self.loc}/sections.json", "sections")}
        refs: dict[str, object] = {}
        for racine in sorted({c.split(" > ")[0] for c in feuilles}):
            if racine not in cats:
                print(f"  + catégorie {racine}")
                cats[racine] = -1 if self.simulation else self.c.json(
                    "POST", f"/help_center/{self.loc}/categories.json",
                    json={"category": {"name": racine, "locale": self.loc}})["category"]["id"]
        for chemin in sorted(feuilles):
            parties = chemin.split(" > ")
            cid = cats[parties[0]]
            nom = SEPARATEUR.join(parties[1:]) or parties[0]
            if (cid, nom) not in secs:
                print(f"  + section {parties[0]}{SEPARATEUR}{nom}")
                secs[(cid, nom)] = -1 if self.simulation else self.c.json(
                    "POST", f"/help_center/{self.loc}/categories/{cid}/sections.json",
                    json={"section": {"name": nom, "locale": self.loc}})["section"]["id"]
            refs[chemin] = secs[(cid, nom)]
        return refs

    def articles_existants(self, categories):
        return {a["title"]: a["id"] for a in self._tout(f"/help_center/{self.loc}/articles.json", "articles")}

    def creer(self, fiche, titre, categorie):
        from kb import etiquettes, rendu_html
        article = {"title": titre, "body": rendu_html(fiche), "locale": self.loc, "draft": self.brouillon,
                   "user_segment_id": self.segment, "label_names": etiquettes(fiche)}
        if self.groupe:
            article["permission_group_id"] = self.groupe
        self.c.req("POST", f"/help_center/{self.loc}/sections/{categorie}/articles.json",
                   json={"article": article, "notify_subscribers": False})

    def mettre_a_jour(self, ref, fiche, titre, categorie):
        from kb import rendu_html
        # titre et contenu se modifient via la traduction de l'article
        self.c.req("PUT", f"/help_center/articles/{ref}/translations/{self.loc}.json",
                   json={"translation": {"title": titre, "body": rendu_html(fiche)}})

"""Confluence (Cloud : API v2 / Data Center : API v1) — base de connaissances de Jira Service Management.

Jira Service Management s'appuie sur un espace Confluence lié au projet de service :
les fiches sont créées comme pages de cet espace, rangées sous une page racine et des
pages de catégories, avec des étiquettes (labels) pour la recherche.
"""
from __future__ import annotations

from .base import Client, Connecteur, ErreurConnecteur

PAGE_RACINE = "Base de connaissances IT (glpi-kb-fr)"
SEPARATEUR = " › "


class Confluence(Connecteur):
    nom = "Confluence / Jira Service Management"
    variables = [
        ("CONFLUENCE_URL", "Cloud : https://SITE.atlassian.net/wiki — Data Center : https://confluence.entreprise.local", True),
        ("CONFLUENCE_SPACE", "clé de l'espace (ex. KB), lié à la base de connaissances JSM", True),
        ("CONFLUENCE_EMAIL", "Cloud : adresse du compte", False),
        ("CONFLUENCE_TOKEN", "Cloud : jeton d'API Atlassian", False),
        ("CONFLUENCE_PAT", "Data Center : jeton d'accès personnel (remplace e-mail + jeton)", False),
        ("CONFLUENCE_PARENT_ID", "id de la page sous laquelle créer la racine (défaut : accueil de l'espace)", False),
        ("CONFLUENCE_API", "auto (défaut), v2 (Cloud) ou v1 (Data Center)", False),
    ]

    def ouvrir(self):
        url = self.env("CONFLUENCE_URL").rstrip("/")
        api = (self.env("CONFLUENCE_API") or "auto").lower()
        self.v2 = api == "v2" or (api == "auto" and "atlassian.net" in url)
        if self.env("CONFLUENCE_PAT"):
            self.c = Client(url, entetes={"Authorization": f"Bearer {self.env('CONFLUENCE_PAT')}"}, verify=self.verify)
        elif self.env("CONFLUENCE_EMAIL") and self.env("CONFLUENCE_TOKEN"):
            self.c = Client(url, auth=(self.env("CONFLUENCE_EMAIL"), self.env("CONFLUENCE_TOKEN")), verify=self.verify)
        else:
            raise SystemExit("Confluence : définir CONFLUENCE_EMAIL + CONFLUENCE_TOKEN (Cloud) ou CONFLUENCE_PAT (Data Center)")
        self.cle = self.env("CONFLUENCE_SPACE")
        if self.v2:
            espaces = self.c.json("GET", "/api/v2/spaces", params={"keys": self.cle})["results"]
            if not espaces:
                raise ErreurConnecteur(f"espace {self.cle} introuvable ou inaccessible")
            self.space_id, accueil = espaces[0]["id"], espaces[0].get("homepageId")
        else:
            esp = self.c.json("GET", f"/rest/api/space/{self.cle}", params={"expand": "homepage"})
            self.space_id, accueil = esp.get("id"), (esp.get("homepage") or {}).get("id")
        self.parent = self.env("CONFLUENCE_PARENT_ID") or accueil
        self.pages = self._lister_pages()

    # ------------------------------------------------------------------ lecture
    def _lister_pages(self) -> dict[str, str]:
        pages: dict[str, str] = {}
        if self.v2:
            chemin = f"/api/v2/spaces/{self.space_id}/pages"
            params = {"limit": 250, "status": "current,draft"}
            while chemin:
                d = self.c.json("GET", chemin, params=params)
                for p in d.get("results", []):
                    pages[p["title"]] = str(p["id"])
                suivant = (d.get("_links") or {}).get("next")
                # les liens « next » commencent par /wiki/… alors que la base contient déjà /wiki
                chemin = suivant[len("/wiki"):] if suivant and suivant.startswith("/wiki") and self.c.base.endswith("/wiki") else suivant
                params = None
        else:
            debut = 0
            while True:
                d = self.c.json("GET", "/rest/api/content",
                                params={"spaceKey": self.cle, "type": "page", "limit": 200, "start": debut})
                for p in d.get("results", []):
                    pages[p["title"]] = str(p["id"])
                if d.get("size", 0) < 200:
                    break
                debut += 200
        return pages

    # ------------------------------------------------------------------ écriture
    def _creer_page(self, titre: str, parent: str, contenu: str, etiquettes: list[str] | None = None) -> str:
        statut = "draft" if self.brouillon else "current"
        if self.v2:
            d = self.c.json("POST", "/api/v2/pages", json={
                "spaceId": self.space_id, "status": statut, "title": titre, "parentId": parent,
                "body": {"representation": "storage", "value": contenu}})
        else:
            d = self.c.json("POST", "/rest/api/content", json={
                "type": "page", "status": statut, "title": titre, "space": {"key": self.cle},
                "ancestors": [{"id": parent}] if parent else [],
                "body": {"storage": {"value": contenu, "representation": "storage"}}})
        pid = str(d["id"])
        if etiquettes:
            self._etiqueter(pid, etiquettes)
        return pid

    def _etiqueter(self, pid: str, etiquettes: list[str]) -> None:
        try:   # endpoint v1, disponible sur Cloud et Data Center
            self.c.req("POST", f"/rest/api/content/{pid}/label",
                       json=[{"prefix": "global", "name": e} for e in etiquettes])
        except ErreurConnecteur as exc:
            print(f"  ! étiquettes non appliquées sur {pid} : {exc}")

    def preparer_categories(self, chemins, feuilles):
        refs: dict[str, str] = {}
        intro = ("<p>Fiches de dépannage IT importées depuis "
                 '<a href="https://github.com/peahfr/glpi-kb-fr">glpi-kb-fr</a> (licence CC BY-SA 4.0).</p>'
                 '<ac:structured-macro ac:name="children"><ac:parameter ac:name="all">true</ac:parameter></ac:structured-macro>')
        racine = self.pages.get(PAGE_RACINE)
        if not racine:
            print(f"  + page racine « {PAGE_RACINE} »")
            racine = "-1" if self.simulation else self._creer_page(PAGE_RACINE, self.parent, intro)
        for chemin in chemins:
            parties = chemin.split(" > ")
            titre = SEPARATEUR.join(parties)
            parent = refs[" > ".join(parties[:-1])] if len(parties) > 1 else racine
            ref = self.pages.get(titre)
            if not ref:
                print(f"  + page de catégorie « {titre} »")
                ref = "-1" if self.simulation else self._creer_page(
                    titre, parent, '<ac:structured-macro ac:name="children" />')
            refs[chemin] = ref
        return refs

    def articles_existants(self, categories):
        return dict(self.pages)

    def creer(self, fiche, titre, categorie):
        from kb import etiquettes, rendu_confluence
        self._creer_page(titre, categorie, rendu_confluence(fiche), etiquettes(fiche))

    def mettre_a_jour(self, ref, fiche, titre, categorie):
        from kb import rendu_confluence
        contenu = rendu_confluence(fiche)
        if self.v2:
            version = self.c.json("GET", f"/api/v2/pages/{ref}")["version"]["number"]
            self.c.req("PUT", f"/api/v2/pages/{ref}", json={
                "id": ref, "status": "current", "title": titre,
                "body": {"representation": "storage", "value": contenu},
                "version": {"number": version + 1, "message": "glpi-kb-fr"}})
        else:
            version = self.c.json("GET", f"/rest/api/content/{ref}", params={"expand": "version"})["version"]["number"]
            self.c.req("PUT", f"/rest/api/content/{ref}", json={
                "id": ref, "type": "page", "title": titre,
                "body": {"storage": {"value": contenu, "representation": "storage"}},
                "version": {"number": version + 1}})

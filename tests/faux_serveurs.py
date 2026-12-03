"""Faux serveurs en mémoire qui imitent les API des outils ITSM (pour les tests hors ligne).

Ils reproduisent les routes, la pagination et les formats de réponse documentés,
pas le comportement complet des produits : un test sur instance de recette reste nécessaire.
"""
from __future__ import annotations

import html
import itertools
import json
import re
from urllib.parse import parse_qs, urlsplit


class Reponse:
    def __init__(self, statut: int, corps=None, entetes=None):
        self.status_code = statut
        self._corps = corps
        self.headers = entetes or {}
        self.content = b"" if corps is None else json.dumps(corps).encode()
        self.text = self.content.decode()

    def json(self):
        return self._corps


class FausseSession:
    """Remplace requests.Session : achemine chaque appel vers le faux serveur courant."""
    serveur = None

    def __init__(self):
        self.headers, self.auth, self.verify = {}, None, True

    def request(self, methode, url, params=None, json=None, data=None, headers=None, timeout=None):
        u = urlsplit(url)
        p = {k: v[0] for k, v in parse_qs(u.query).items()}
        p.update({k: str(v) for k, v in (params or {}).items()})
        entetes = {**self.headers, **(headers or {})}
        statut, corps = self.serveur.traiter(methode, u.path, p, json, data, entetes, self.auth)
        return Reponse(statut, corps)


class Base:
    def __init__(self):
        self.ids = itertools.count(1001)
        self.appels: list[tuple[str, str]] = []

    def traiter(self, m, chemin, p, js, data, entetes, auth):
        self.appels.append((m, chemin))
        return self.router(m, chemin, p, js, data, entetes, auth)

    def ecritures(self):
        return [a for a in self.appels if a[0] in ("POST", "PUT", "PATCH")]


# --------------------------------------------------------------------------- GLPI
class FauxGlpi(Base):
    def __init__(self):
        super().__init__()
        self.cats, self.articles, self.liens, self.cibles = {}, {}, [], []

    def _completename(self, cid):
        c, noms = self.cats.get(cid), []
        while c:
            noms.insert(0, c["name"])
            c = self.cats.get(c["knowbaseitemcategories_id"])
        return html.escape(" > ".join(noms))   # GLPI 10 renvoie « &gt; » encodé

    def router(self, m, chemin, p, js, data, entetes, auth):
        chemin = chemin.removeprefix("/apirest.php")
        if chemin == "/initSession":
            assert entetes.get("App-Token") and entetes["Authorization"].startswith("user_token ")
            return 200, {"session_token": "sess"}
        assert entetes.get("Session-Token") == "sess"
        if chemin == "/killSession":
            return 200, None
        typ, _, ident = chemin.strip("/").partition("/")
        if m == "GET":
            source = {"KnowbaseItemCategory": [dict(c, completename=self._completename(i)) for i, c in self.cats.items()],
                      "KnowbaseItem": list(self.articles.values())}[typ]
            a, b = map(int, p["range"].split("-"))
            if source and a >= len(source):
                return 400, ["ERROR_RANGE_EXCEED_TOTAL"]
            return (206 if len(source) > b + 1 else 200), source[a:b + 1]
        if m == "POST":
            i, donnees = next(self.ids), dict(js["input"])
            if typ == "KnowbaseItemCategory":
                self.cats[i] = {"id": i, **donnees}
            elif typ == "KnowbaseItem":
                self.articles[i] = {"id": i, **donnees}
            elif typ == "KnowbaseItem_KnowbaseItemCategory":
                self.liens.append(donnees)
            elif typ == "Entity_KnowbaseItem":
                self.cibles.append(donnees)
            return 201, {"id": i, "message": ""}
        if m == "PUT":
            self.articles[int(ident)].update(js["input"])
            return 200, [{ident: True, "message": ""}]
        return 404, {}


# --------------------------------------------------------------------------- Confluence (v2 Cloud + v1 Data Center)
class FauxConfluence(Base):
    PAGE = 100

    def __init__(self):
        super().__init__()
        self.pages, self.labels = {}, {}
        self.pages["1"] = {"id": "1", "title": "Accueil KB", "parentId": None, "status": "current",
                           "body": "", "version": 1}

    def router(self, m, chemin, p, js, data, entetes, auth):
        chemin = chemin.removeprefix("/wiki")
        if chemin == "/api/v2/spaces":
            return 200, {"results": [{"id": "77", "key": p["keys"], "homepageId": "1"}] if p["keys"] == "KB" else []}
        if chemin == "/rest/api/space/KB":
            return 200, {"id": 77, "key": "KB", "homepage": {"id": "1"}}
        if chemin == "/api/v2/spaces/77/pages" and m == "GET":
            tous, debut = list(self.pages.values()), int(p.get("cursor", 0))
            lot, liens = tous[debut:debut + self.PAGE], {}
            if debut + self.PAGE < len(tous):
                liens["next"] = f"/wiki/api/v2/spaces/77/pages?cursor={debut + self.PAGE}"
            return 200, {"results": [{"id": x["id"], "title": x["title"]} for x in lot], "_links": liens}
        if chemin == "/rest/api/content" and m == "GET":
            tous, debut, lim = list(self.pages.values()), int(p["start"]), int(p["limit"])
            lot = tous[debut:debut + lim]
            return 200, {"results": [{"id": x["id"], "title": x["title"]} for x in lot], "size": len(lot)}
        if chemin in ("/api/v2/pages", "/rest/api/content") and m == "POST":
            v2 = chemin.startswith("/api/v2")
            titre = js["title"]
            if any(x["title"] == titre for x in self.pages.values()):
                return 400, {"message": "A page with this title already exists"}
            i = str(next(self.ids))
            self.pages[i] = {"id": i, "title": titre, "status": js["status"], "version": 1,
                             "parentId": js["parentId"] if v2 else js["ancestors"][0]["id"],
                             "body": js["body"]["value"] if v2 else js["body"]["storage"]["value"]}
            return 200, {"id": i}
        mt = re.fullmatch(r"/rest/api/content/(\d+)/label", chemin)
        if mt:
            self.labels.setdefault(mt.group(1), set()).update(x["name"] for x in js)
            return 200, {}
        mt = re.fullmatch(r"(?:/api/v2/pages|/rest/api/content)/(\d+)", chemin)
        if mt:
            page = self.pages[mt.group(1)]
            if m == "GET":
                return 200, {"id": page["id"], "version": {"number": page["version"]}}
            if m == "PUT":
                assert js["version"]["number"] == page["version"] + 1, "numéro de version attendu = actuel + 1"
                v2 = chemin.startswith("/api/v2")
                page.update(title=js["title"], version=js["version"]["number"],
                            body=js["body"]["value"] if v2 else js["body"]["storage"]["value"])
                return 200, {"id": page["id"]}
        return 404, {"message": f"route inconnue {m} {chemin}"}


# --------------------------------------------------------------------------- ServiceNow
class FauxServiceNow(Base):
    KB = "a" * 32

    def __init__(self):
        super().__init__()
        self.tables = {"kb_knowledge_base": [{"sys_id": self.KB, "title": "IT"}], "kb_category": [], "kb_knowledge": []}

    def router(self, m, chemin, p, js, data, entetes, auth):
        assert auth == ("integration", "secret")
        mt = re.fullmatch(r"/api/now/table/(\w+)(?:/(\w+))?", chemin)
        table, sys_id = mt.group(1), mt.group(2)
        lignes = self.tables[table]
        if m == "GET":
            filtres = dict(c.split("=", 1) for c in p.get("sysparm_query", "").split("^") if "=" in c)
            res = [l for l in lignes if all(str(l.get(k, "true" if k == "active" else "")) == v for k, v in filtres.items())]
            debut, lim = int(p.get("sysparm_offset", 0)), int(p.get("sysparm_limit", 10000))
            return 200, {"result": res[debut:debut + lim]}
        if m == "POST":
            ligne = {"sys_id": f"{next(self.ids):032x}", **js}
            lignes.append(ligne)
            return 201, {"result": ligne}
        if m == "PATCH":
            ligne = next(l for l in lignes if l["sys_id"] == sys_id)
            ligne.update(js)
            return 200, {"result": ligne}
        return 404, {}


# --------------------------------------------------------------------------- Zendesk Guide
class FauxZendesk(Base):
    PAGE = 100

    def __init__(self):
        super().__init__()
        self.cats, self.sections, self.articles = {}, {}, {}

    def _page(self, cle, objets, chemin, p):
        page = int(p.get("page", 1))
        lot = objets[(page - 1) * self.PAGE: page * self.PAGE]
        suivant = f"https://acme.zendesk.com{chemin}?page={page + 1}&per_page={self.PAGE}" \
            if page * self.PAGE < len(objets) else None
        return 200, {cle: lot, "next_page": suivant}

    def router(self, m, chemin, p, js, data, entetes, auth):
        assert auth == ("agent@acme.fr/token", "zdtoken")
        c = chemin.removeprefix("/api/v2")
        if c == "/guide/permission_groups.json":
            return 200, {"permission_groups": [{"id": 42, "name": "Managers"}]}
        if c == "/help_center/fr/categories.json":
            if m == "GET":
                return self._page("categories", list(self.cats.values()), chemin, p)
            i = next(self.ids)
            self.cats[i] = {"id": i, **js["category"]}
            return 201, {"category": self.cats[i]}
        if c == "/help_center/fr/sections.json":
            return self._page("sections", list(self.sections.values()), chemin, p)
        mt = re.fullmatch(r"/help_center/fr/categories/(\d+)/sections\.json", c)
        if mt:
            i = next(self.ids)
            self.sections[i] = {"id": i, "category_id": int(mt.group(1)), **js["section"]}
            return 201, {"section": self.sections[i]}
        if c == "/help_center/fr/articles.json":
            return self._page("articles", list(self.articles.values()), chemin, p)
        mt = re.fullmatch(r"/help_center/fr/sections/(\d+)/articles\.json", c)
        if mt:
            a = js["article"]
            assert a.get("title") and a.get("locale") and "user_segment_id" in a and "permission_group_id" in a
            i = next(self.ids)
            self.articles[i] = {"id": i, "section_id": int(mt.group(1)), "notify": js.get("notify_subscribers"), **a}
            return 201, {"article": self.articles[i]}
        mt = re.fullmatch(r"/help_center/articles/(\d+)/translations/fr\.json", c)
        if mt and m == "PUT":
            self.articles[int(mt.group(1))].update(js["translation"])
            return 200, {"translation": js["translation"]}
        return 404, {"error": f"route inconnue {m} {c}"}


# --------------------------------------------------------------------------- Freshservice
class FauxFreshservice(Base):
    def __init__(self):
        super().__init__()
        self.cats, self.dossiers, self.articles = {}, {}, {}

    @staticmethod
    def _page(cle, objets, p):
        page, n = int(p.get("page", 1)), int(p.get("per_page", 30))
        assert n <= 100
        return 200, {cle: objets[(page - 1) * n: page * n]}

    def router(self, m, chemin, p, js, data, entetes, auth):
        assert auth == ("fskey", "X")
        c = chemin.removeprefix("/api/v2/solutions")
        if c == "/categories":
            if m == "GET":
                return self._page("categories", list(self.cats.values()), p)
            i = next(self.ids)
            self.cats[i] = {"id": i, **js}
            return 201, {"category": self.cats[i]}
        if c == "/folders":
            if m == "GET":
                return self._page("folders", [d for d in self.dossiers.values() if d["category_id"] == int(p["category_id"])], p)
            assert js["visibility"] in range(1, 7)
            i = next(self.ids)
            self.dossiers[i] = {"id": i, **js}
            return 201, {"folder": self.dossiers[i]}
        if c == "/articles":
            if m == "GET":
                if "folder_id" not in p:
                    return 400, {"description": "folder_id is required"}
                return self._page("articles", [a for a in self.articles.values() if a["folder_id"] == int(p["folder_id"])], p)
            assert js["status"] in (1, 2) and js["article_type"] in (1, 2)
            i = next(self.ids)
            self.articles[i] = {"id": i, **js}
            return 201, {"article": self.articles[i]}
        mt = re.fullmatch(r"/articles/(\d+)", c)
        if mt and m == "PUT":
            self.articles[int(mt.group(1))].update(js)
            return 200, {"article": self.articles[int(mt.group(1))]}
        return 404, {}


# --------------------------------------------------------------------------- iTop
class FauxItop(Base):
    def __init__(self):
        super().__init__()
        self.objets = {"FAQCategory": {}, "FAQ": {}}
        self.modifs: list[str] = []

    def ecritures(self):   # tout passe en POST : seules les opérations hors core/get écrivent
        return self.modifs

    def router(self, m, chemin, p, js, data, entetes, auth):
        assert chemin == "/webservices/rest.php" and m == "POST" and p["version"] == "1.3"
        if data.get("auth_token") != "itoken":
            return 200, {"code": 1, "message": "Error: Invalid login"}
        op = json.loads(data["json_data"])
        classe = op["class"]
        if op["operation"] != "core/get":
            self.modifs.append(op["operation"])
        if op["operation"] == "core/get":
            assert op["key"] == f"SELECT {classe}"
            objs = {f"{classe}::{k}": {"code": 0, "class": classe, "key": str(k), "fields": v}
                    for k, v in self.objets[classe].items()}
            return 200, {"code": 0, "objects": objs or None, "message": f"Found: {len(objs)}"}
        if op["operation"] == "core/create":
            if classe == "FAQ":
                assert set(op["fields"]) <= {"title", "summary", "description", "category_id", "error_code", "key_words", "domains"}
                assert str(op["fields"]["category_id"]) in map(str, self.objets["FAQCategory"])
            i = next(self.ids)
            self.objets[classe][i] = dict(op["fields"])
            return 200, {"code": 0, "objects": {f"{classe}::{i}": {"code": 0, "key": str(i), "fields": {"id": str(i)}}}}
        if op["operation"] == "core/update":
            self.objets[classe][int(op["key"])].update(op["fields"])
            return 200, {"code": 0, "objects": {f"{classe}::{op['key']}": {"code": 0, "key": str(op["key"])}}}
        return 200, {"code": 2, "message": "unsupported operation"}

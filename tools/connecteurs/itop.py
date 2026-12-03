"""iTop (Combodo) — API REST/JSON (webservices/rest.php), classes FAQ et FAQCategory."""
from __future__ import annotations

import json

from .base import Client, Connecteur, ErreurConnecteur

SEPARATEUR = " / "   # FAQCategory n'a pas de hiérarchie : le chemin devient le nom


class Itop(Connecteur):
    nom = "iTop"
    variables = [
        ("ITOP_URL", "URL d'iTop, ex. https://itop.entreprise.local", True),
        ("ITOP_TOKEN", "jeton d'application ou personnel (recommandé)", False),
        ("ITOP_USER", "à défaut de jeton : compte avec le profil « REST Services User »", False),
        ("ITOP_PASSWORD", "mot de passe du compte", False),
        ("ITOP_API_VERSION", "version de l'API REST (défaut : 1.3)", False),
    ]

    def ouvrir(self):
        self.c = Client(self.env("ITOP_URL") + "/webservices", verify=self.verify)
        if self.env("ITOP_TOKEN"):
            self.auth = {"auth_token": self.env("ITOP_TOKEN")}
        elif self.env("ITOP_USER") and self.env("ITOP_PASSWORD"):
            self.auth = {"auth_user": self.env("ITOP_USER"), "auth_pwd": self.env("ITOP_PASSWORD")}
        else:
            raise SystemExit("iTop : définir ITOP_TOKEN, ou ITOP_USER + ITOP_PASSWORD")
        self.version = self.env("ITOP_API_VERSION", "1.3")

    def _appel(self, operation: dict) -> dict:
        r = self.c.json("POST", "/rest.php", params={"version": self.version},
                        data={**self.auth, "json_data": json.dumps(operation, ensure_ascii=False)})
        if r.get("code", 0) != 0:
            raise ErreurConnecteur(f"{operation['operation']} : {r.get('message')}")
        return r

    def _objets(self, classe: str, champs: str) -> dict[str, str]:
        r = self._appel({"operation": "core/get", "class": classe, "key": f"SELECT {classe}", "output_fields": champs})
        return {o["fields"][champs]: str(o["key"]) for o in (r.get("objects") or {}).values()}

    def _creer(self, classe: str, champs: dict) -> str:
        r = self._appel({"operation": "core/create", "comment": "glpi-kb-fr", "class": classe,
                         "fields": champs, "output_fields": "id"})
        return str(next(iter(r["objects"].values()))["key"])

    def preparer_categories(self, chemins, feuilles):
        existantes = self._objets("FAQCategory", "name")
        refs = {}
        for chemin in sorted(feuilles):
            nom = chemin.replace(" > ", SEPARATEUR)
            if nom not in existantes:
                print(f"  + catégorie {nom}")
                existantes[nom] = "-1" if self.simulation else self._creer("FAQCategory", {"name": nom})
            refs[chemin] = existantes[nom]
        return refs

    def articles_existants(self, categories):
        return self._objets("FAQ", "title")

    def _champs(self, fiche, titre, categorie):
        from kb import rendu_html, resume
        return {"title": titre, "summary": resume(fiche), "description": rendu_html(fiche),
                "category_id": categorie, "key_words": ", ".join(map(str, fiche.meta["mots_cles"]))[:255]}

    def creer(self, fiche, titre, categorie):
        self._creer("FAQ", self._champs(fiche, titre, categorie))

    def mettre_a_jour(self, ref, fiche, titre, categorie):
        self._appel({"operation": "core/update", "comment": "glpi-kb-fr", "class": "FAQ", "key": int(ref),
                     "fields": self._champs(fiche, titre, categorie), "output_fields": "id"})

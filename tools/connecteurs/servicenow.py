"""ServiceNow — Table API (kb_knowledge, kb_category, kb_knowledge_base)."""
from __future__ import annotations

import re

from .base import Client, Connecteur, ErreurConnecteur

RE_SYS_ID = re.compile(r"^[0-9a-f]{32}$")


class ServiceNow(Connecteur):
    nom = "ServiceNow"
    variables = [
        ("SN_INSTANCE", "URL de l'instance, ex. https://entreprise.service-now.com", True),
        ("SN_USER", "compte d'intégration (rôles knowledge_admin ou équivalent)", True),
        ("SN_PASSWORD", "mot de passe du compte", True),
        ("SN_KB", "base de connaissances cible : sys_id ou titre exact (ex. IT)", True),
    ]

    def ouvrir(self):
        self.c = Client(self.env("SN_INSTANCE") + "/api/now/table", auth=(self.env("SN_USER"), self.env("SN_PASSWORD")),
                        entetes={"Content-Type": "application/json"}, verify=self.verify)
        kb = self.env("SN_KB")
        if RE_SYS_ID.match(kb):
            self.kb = kb
        else:
            r = self.c.json("GET", "/kb_knowledge_base", params={"sysparm_query": f"title={kb}", "sysparm_fields": "sys_id,title"})
            if not r.get("result"):
                raise ErreurConnecteur(f"base de connaissances « {kb} » introuvable")
            self.kb = r["result"][0]["sys_id"]

    def _tout(self, table: str, requete: str, champs: str) -> list[dict]:
        resultat, offset, pas = [], 0, 1000
        while True:
            lot = self.c.json("GET", f"/{table}", params={
                "sysparm_query": requete, "sysparm_fields": champs, "sysparm_limit": pas,
                "sysparm_offset": offset, "sysparm_exclude_reference_link": "true"}).get("result", [])
            resultat.extend(lot)
            if len(lot) < pas:
                return resultat
            offset += pas

    def preparer_categories(self, chemins, feuilles):
        cats = self._tout("kb_category", f"kb_knowledge_base={self.kb}", "sys_id,label,parent_id")
        par_id = {c["sys_id"]: c for c in cats}

        def chemin_de(c):
            parties, courant, garde = [], c, 0
            while courant and garde < 20:
                parties.insert(0, courant["label"])
                courant = par_id.get(courant.get("parent_id") or "")
                garde += 1
            return " > ".join(parties)

        refs = {chemin_de(c): c["sys_id"] for c in cats}
        for chemin in chemins:
            if chemin in refs:
                continue
            parties = chemin.split(" > ")
            parent = refs.get(" > ".join(parties[:-1])) if len(parties) > 1 else None
            print(f"  + catégorie {chemin}")
            if self.simulation:
                refs[chemin] = "-1"
                continue
            r = self.c.json("POST", "/kb_category", json={
                "label": parties[-1], "value": re.sub(r"\W+", "_", parties[-1].lower()).strip("_"),
                "kb_knowledge_base": self.kb, "active": "true",
                "parent_table": "kb_category" if parent else "kb_knowledge_base",
                "parent_id": parent or self.kb})
            refs[chemin] = r["result"]["sys_id"]
        return refs

    def articles_existants(self, categories):
        arts = self._tout("kb_knowledge", f"kb_knowledge_base={self.kb}^active=true", "sys_id,short_description")
        return {a["short_description"]: a["sys_id"] for a in arts}

    def _donnees(self, fiche, titre, categorie):
        from kb import rendu_html
        return {"short_description": titre, "text": rendu_html(fiche), "kb_category": categorie,
                "meta": ", ".join(map(str, fiche.meta["mots_cles"]))}

    def creer(self, fiche, titre, categorie):
        d = self._donnees(fiche, titre, categorie)
        d.update({"kb_knowledge_base": self.kb, "article_type": "html",
                  "workflow_state": "draft" if self.brouillon else "published"})
        self.c.req("POST", "/kb_knowledge", json=d)

    def mettre_a_jour(self, ref, fiche, titre, categorie):
        self.c.req("PATCH", f"/kb_knowledge/{ref}", json=self._donnees(fiche, titre, categorie))

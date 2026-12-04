"""
title: GLPI (lecture de tickets)
author: glpi-kb-fr
author_url: https://github.com/peahfr/glpi-kb-fr
version: 1.0.0
license: MIT
description: Permet à l'assistant de lire un ticket GLPI (description, suivis, tâches, solution) via l'API REST v1, pour le résumer ou proposer une piste de résolution. Lecture seule.
"""

import html
import re

import aiohttp
from pydantic import BaseModel, Field

STATUTS = {1: "Nouveau", 2: "En cours (attribué)", 3: "En cours (planifié)", 4: "En attente", 5: "Résolu", 6: "Clos"}


def texte_brut(contenu) -> str:
    """GLPI stocke du HTML (parfois encodé deux fois) : on le ramène à du texte lisible."""
    t = html.unescape(html.unescape(str(contenu or "")))
    t = re.sub(r"<\s*(br|/p|/div|/li)\s*/?>", "\n", t, flags=re.I)
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


class Tools:
    class Valves(BaseModel):
        glpi_url: str = Field("https://glpi.entreprise.local", description="URL de GLPI, sans /apirest.php")
        app_token: str = Field("", description="App-Token du client API GLPI (restreint à l'IP d'Open WebUI)")
        user_token: str = Field("", description="Jeton d'API d'un compte GLPI en LECTURE SEULE sur les tickets")
        verifier_tls: bool = Field(True, description="Vérifier le certificat de GLPI (à laisser activé)")
        max_suivis: int = Field(30, description="Nombre maximal de suivis renvoyés à l'assistant")

    def __init__(self):
        self.valves = self.Valves()

    async def lire_ticket(self, ticket_id: int) -> str:
        """
        Lit un ticket GLPI : titre, statut, catégorie, description, suivis, tâches et solution.
        Utiliser cet outil quand l'utilisateur donne un numéro de ticket (par exemple « résume le ticket 4127 »).
        :param ticket_id: Numéro du ticket GLPI.
        :return: Le contenu du ticket en texte.
        """
        v = self.valves
        if not v.app_token or not v.user_token:
            return "Outil GLPI non configuré : renseigner App-Token et jeton utilisateur dans les réglages (Valves)."
        base = v.glpi_url.rstrip("/") + "/apirest.php"
        entetes = {"App-Token": v.app_token, "Content-Type": "application/json"}
        delai = aiohttp.ClientTimeout(total=30)
        async with aiohttp.ClientSession(headers=entetes, timeout=delai) as s:
            async with s.get(f"{base}/initSession", headers={"Authorization": f"user_token {v.user_token}"},
                             ssl=v.verifier_tls) as r:
                if r.status != 200:
                    return f"Connexion à GLPI refusée (HTTP {r.status}) : vérifier les jetons et l'accès à l'API."
                jeton = (await r.json())["session_token"]
            s.headers["Session-Token"] = jeton
            try:
                async with s.get(f"{base}/Ticket/{int(ticket_id)}", params={"expand_dropdowns": "true"},
                                 ssl=v.verifier_tls) as r:
                    if r.status == 404:
                        return f"Le ticket {ticket_id} n'existe pas."
                    if r.status != 200:
                        return f"Lecture du ticket {ticket_id} impossible (HTTP {r.status}) : droits du compte ?"
                    t = await r.json()

                async def liste(sous_type: str) -> list:
                    async with s.get(f"{base}/Ticket/{int(ticket_id)}/{sous_type}",
                                     params={"range": f"0-{max(1, v.max_suivis) - 1}", "sort": "date",
                                             "order": "ASC"}, ssl=v.verifier_tls) as rr:
                        return await rr.json() if rr.status in (200, 206) else []

                suivis, taches, solutions = await liste("ITILFollowup"), await liste("TicketTask"), await liste("ITILSolution")
            finally:
                async with s.get(f"{base}/killSession", ssl=v.verifier_tls):
                    pass

        lignes = [
            f"Ticket {t.get('id')} : {texte_brut(t.get('name'))}",
            f"Statut : {STATUTS.get(t.get('status'), t.get('status'))} · Catégorie : {texte_brut(t.get('itilcategories_id')) or '—'}"
            f" · Ouvert le : {t.get('date')}",
            "", "Description :", texte_brut(t.get("content")),
        ]
        for titre, elements in (("Suivis", suivis), ("Tâches", taches), ("Solution", solutions)):
            if elements:
                lignes += ["", f"{titre} :"]
                lignes += [f"- [{e.get('date') or e.get('date_creation')}] {texte_brut(e.get('content'))}" for e in elements]
        return "\n".join(lignes)

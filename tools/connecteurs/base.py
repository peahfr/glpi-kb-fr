"""Socle commun des connecteurs : client HTTP, configuration et boucle d'import."""
from __future__ import annotations

import html
import json
import os
import sys
import time

import requests

# Remplaçable dans les tests (faux serveurs)
FABRIQUE_SESSION = requests.Session


class ErreurConnecteur(Exception):
    pass


class Client:
    """Petit client JSON avec gestion des limites de débit (HTTP 429)."""

    def __init__(self, base: str, auth=None, entetes: dict | None = None, verify: bool = True):
        self.base = base.rstrip("/")
        self.s = FABRIQUE_SESSION()
        self.s.verify = verify
        if auth:
            self.s.auth = auth
        self.s.headers.update({"Accept": "application/json", **(entetes or {})})

    def url(self, chemin: str) -> str:
        return chemin if chemin.startswith("http") else self.base + chemin

    def req(self, methode: str, chemin: str, ok=(200, 201, 202, 204, 206), **kw) -> requests.Response:
        for _ in range(5):
            r = self.s.request(methode, self.url(chemin), timeout=60, **kw)
            if r.status_code != 429:
                break
            time.sleep(min(int(r.headers.get("Retry-After", "5") or 5), 60))
        if r.status_code not in ok:
            raise ErreurConnecteur(f"{methode} {chemin} → HTTP {r.status_code} : {r.text[:400]}")
        return r

    def json(self, methode: str, chemin: str, **kw):
        r = self.req(methode, chemin, **kw)
        return r.json() if r.content else {}


class Connecteur:
    """Interface commune. Chaque outil implémente les quatre méthodes ci-dessous."""

    nom = ""
    # (variable, description, obligatoire)
    variables: list[tuple[str, str, bool]] = []

    def __init__(self, args):
        self.args = args
        self.simulation = bool(getattr(args, "dry_run", False))
        self.brouillon = bool(getattr(args, "brouillon", False))
        self.verify = not getattr(args, "insecure", False)
        manquantes = [v for v, _, obligatoire in self.variables if obligatoire and not os.environ.get(v)]
        if manquantes:
            aide = "\n".join(f"  {v:28} {d}" for v, d, _ in self.variables)
            sys.exit(f"Variables manquantes pour « {self.nom} » : {', '.join(manquantes)}\n{aide}\n(voir IMPORT.md)")

    @staticmethod
    def env(nom: str, defaut: str | None = None) -> str | None:
        return os.environ.get(nom, defaut)

    def ouvrir(self) -> None:  # connexion, résolution des identifiants de l'outil
        pass

    def fermer(self) -> None:
        pass

    def preparer_categories(self, chemins: list[str], feuilles: set[str]) -> dict[str, object]:
        """Crée la structure manquante. Renvoie {chemin complet: référence de la catégorie}."""
        raise NotImplementedError

    def articles_existants(self, categories: dict[str, object]) -> dict[str, object]:
        """Renvoie {titre: référence} des articles déjà présents (pour la mise à jour)."""
        raise NotImplementedError

    def creer(self, fiche, titre: str, categorie) -> None:
        raise NotImplementedError

    def mettre_a_jour(self, ref, fiche, titre: str, categorie) -> None:
        raise NotImplementedError


def normaliser(titre: str) -> str:
    return html.unescape(titre or "").strip()


def charger_selection(chemin, fiches) -> set[str] | None:
    """Lit un selection.json (sélecteur web) : {"ids": [...]} ou simple liste d'identifiants."""
    if not chemin:
        return None
    try:
        with open(chemin, encoding="utf-8") as fh:
            donnees = json.load(fh)
    except (OSError, ValueError) as exc:
        sys.exit(f"✗ Sélection illisible ({chemin}) : {exc}")
    ids = set(donnees["ids"] if isinstance(donnees, dict) else donnees)
    inconnus = ids - {f.id for f in fiches}
    if inconnus:
        print(f"  ! {len(inconnus)} identifiant(s) inconnu(s) ignoré(s) : {', '.join(sorted(inconnus)[:5])}…")
    return ids


def pousser(fiches, args) -> None:
    from kb import categories_chemins  # import tardif (évite l'import circulaire)
    from connecteurs import CONNECTEURS

    ids = charger_selection(getattr(args, "selection", None), fiches)
    niveaux = getattr(args, "niveau", None)
    selection = [f for f in fiches
                 if (not args.domaine or f.prefixe in args.domaine)
                 and (ids is None or f.id in ids)
                 and (not niveaux or f.meta["niveau"] in niveaux)]
    connecteur = CONNECTEURS[args.cible](args)
    print(f"{'[SIMULATION] ' if connecteur.simulation else ''}{len(selection)} fiches → {connecteur.nom}")
    connecteur.ouvrir()
    try:
        categories = connecteur.preparer_categories(categories_chemins(selection), {f.categorie for f in selection})
        existants = {normaliser(t): ref for t, ref in connecteur.articles_existants(categories).items()}
        crees = maj = 0
        for f in selection:
            titre = f"[{f.meta['niveau']}] {f.titre}" if args.prefixe_niveau else f.titre
            if titre in existants:
                maj += 1
                if not connecteur.simulation:
                    connecteur.mettre_a_jour(existants[titre], f, titre, categories[f.categorie])
            else:
                crees += 1
                print(f"  + {f.id} {titre}")
                if not connecteur.simulation:
                    connecteur.creer(f, titre, categories[f.categorie])
        print(f"✓ {crees} créées, {maj} mises à jour{' (simulation)' if connecteur.simulation else ''}")
    except ErreurConnecteur as exc:
        sys.exit(f"✗ {connecteur.nom} : {exc}")
    finally:
        connecteur.fermer()

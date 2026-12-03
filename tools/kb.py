#!/usr/bin/env python3
"""
glpi-kb-fr : outil de gestion de la base de connaissances.

Commandes :
  lint                 Vérifie toutes les fiches (métadonnées, sections, doublons).
  build                Génère dist/ : CSV (Data Injection), catégories, JSONL (RAG), HTML.
  stats                Affiche le nombre de fiches par domaine et par niveau.
  new DOMAINE "Titre"  Crée une fiche vide avec le prochain identifiant libre.
  push                 Importe / met à jour les fiches dans GLPI via l'API REST v1.

Exemples :
  python tools/kb.py lint
  python tools/kb.py build
  python tools/kb.py new LIN "Le serveur ne répond plus en SSH"
  GLPI_URL=https://glpi.exemple.fr GLPI_APP_TOKEN=xxx GLPI_USER_TOKEN=yyy \
      python tools/kb.py push --dry-run
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import html
import json
import os
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

try:
    import yaml
    import markdown
except ImportError:  # pragma: no cover
    sys.exit("Dépendances manquantes : pip install -r requirements.txt")

ROOT = Path(__file__).resolve().parent.parent
KB_DIR = ROOT / "kb"
DIST_DIR = ROOT / "dist"
REPO_URL = "https://github.com/peahfr/glpi-kb-fr"
LICENCE = "CC BY-SA 4.0"

# Préfixe d'identifiant -> (dossier, catégorie racine GLPI)
DOMAINES: dict[str, tuple[str, str]] = {
    "UTIL": ("01-comptes-acces", "Comptes et accès"),
    "POSTE": ("02-poste-windows", "Poste de travail Windows"),
    "MSO": ("03-microsoft-365-usage", "Microsoft 365 (utilisateurs)"),
    "IMP": ("04-impression-peripheriques", "Impression et périphériques"),
    "ADS": ("05-windows-server-ad", "Windows Server et Active Directory"),
    "ENTRA": ("06-entra-intune-m365-admin", "Microsoft 365, Entra ID et Intune (administration)"),
    "NET": ("07-reseau", "Réseau"),
    "LIN": ("08-linux", "Linux"),
    "DEB": ("09-debian-ubuntu", "Debian et Ubuntu"),
    "WEB": ("10-web-tls", "Serveurs web et certificats"),
    "BDD": ("11-bases-de-donnees", "Bases de données"),
    "VIRT": ("12-virtualisation-sauvegarde", "Virtualisation et sauvegarde"),
    "DOCK": ("13-conteneurs", "Conteneurs (Docker / Podman)"),
    "K8S": ("14-kubernetes", "Kubernetes"),
    "CICD": ("15-ci-cd", "CI/CD"),
    "IAC": ("16-infra-as-code", "Infrastructure as Code"),
    "SEC": ("17-securite", "Sécurité et réponse à incident"),
    "SUP": ("18-supervision", "Supervision et observabilité"),
    "AZ": ("19-azure", "Microsoft Azure"),
    "AWS": ("20-aws", "Amazon Web Services"),
    "GCP": ("21-gcp", "Google Cloud"),
    "MW": ("22-middleware", "Middleware, cache et messagerie"),
    "GLPI": ("23-glpi", "GLPI"),
}

NIVEAUX = {"N1", "N2", "N3"}
SECTIONS_OBLIGATOIRES = ["## Symptômes", "## Diagnostic", "## Résolution", "## Vérification"]
CHAMPS_OBLIGATOIRES = ["id", "titre", "categorie", "niveau", "faq", "mots_cles", "maj"]
RE_ID = re.compile(r"^([A-Z0-9]+)-(\d{3})$")
RE_MAJ = re.compile(r"^\d{4}-\d{2}$")


@dataclass
class Fiche:
    path: Path
    meta: dict
    corps: str
    erreurs: list[str] = field(default_factory=list)

    @property
    def id(self) -> str:
        return str(self.meta.get("id", ""))

    @property
    def prefixe(self) -> str:
        return self.id.split("-")[0] if "-" in self.id else ""


def slugify(texte: str, maxlen: int = 60) -> str:
    texte = unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode()
    texte = re.sub(r"[^a-zA-Z0-9]+", "-", texte).strip("-").lower()
    return texte[:maxlen].rstrip("-")


def lire_fiche(path: Path) -> Fiche:
    brut = path.read_text(encoding="utf-8")
    if not brut.startswith("---\n"):
        return Fiche(path, {}, brut, ["front matter YAML absent (le fichier doit commencer par ---)"])
    try:
        _, fm, corps = brut.split("---\n", 2)
        meta = yaml.safe_load(fm) or {}
    except Exception as exc:  # noqa: BLE001
        return Fiche(path, {}, brut, [f"front matter illisible : {exc}"])
    return Fiche(path, meta, corps.strip() + "\n")


def charger_fiches() -> list[Fiche]:
    return [lire_fiche(p) for p in sorted(KB_DIR.rglob("*.md"))]


def verifier(fiches: list[Fiche]) -> int:
    ids: dict[str, Path] = {}
    titres: dict[str, Path] = {}
    for f in fiches:
        if f.erreurs:
            continue
        m = f.meta
        for champ in CHAMPS_OBLIGATOIRES:
            if champ not in m or m[champ] in (None, "", []):
                f.erreurs.append(f"champ obligatoire manquant : {champ}")
        mid = RE_ID.match(f.id)
        if not mid:
            f.erreurs.append(f"id invalide : {f.id!r} (format attendu PREFIXE-000)")
        elif mid.group(1) not in DOMAINES:
            f.erreurs.append(f"préfixe inconnu : {mid.group(1)}")
        else:
            dossier, racine = DOMAINES[mid.group(1)]
            if f.path.parent.name != dossier:
                f.erreurs.append(f"mauvais dossier : attendu kb/{dossier}/")
            if not str(m.get("categorie", "")).startswith(racine):
                f.erreurs.append(f"la catégorie doit commencer par « {racine} »")
        if m.get("niveau") not in NIVEAUX:
            f.erreurs.append(f"niveau invalide : {m.get('niveau')!r} (N1, N2 ou N3)")
        if not isinstance(m.get("faq"), bool):
            f.erreurs.append("faq doit valoir true ou false")
        if not isinstance(m.get("mots_cles"), list) or len(m.get("mots_cles") or []) < 2:
            f.erreurs.append("mots_cles : au moins 2 mots-clés")
        if not RE_MAJ.match(str(m.get("maj", ""))):
            f.erreurs.append("maj doit être au format AAAA-MM")
        for section in SECTIONS_OBLIGATOIRES:
            if section not in f.corps:
                f.erreurs.append(f"section manquante : {section}")
        if len(f.corps.split()) < 60:
            f.erreurs.append("fiche trop courte (< 60 mots)")
        if f.id in ids:
            f.erreurs.append(f"id en double avec {ids[f.id].relative_to(ROOT)}")
        ids.setdefault(f.id, f.path)
        cle_titre = str(m.get("titre", "")).strip().lower()
        if cle_titre in titres:
            f.erreurs.append(f"titre en double avec {titres[cle_titre].relative_to(ROOT)}")
        titres.setdefault(cle_titre, f.path)

    # Renvois internes (ex. « voir UTIL-002 ») : la fiche citée doit exister
    re_renvoi = re.compile(r"\b(" + "|".join(DOMAINES) + r")-(\d{3})\b")
    for f in fiches:
        for pre, num in set(re_renvoi.findall(f.corps)):
            if f"{pre}-{num}" not in ids:
                f.erreurs.append(f"renvoi vers une fiche inexistante : {pre}-{num}")

    nb_err = 0
    for f in fiches:
        for e in f.erreurs:
            print(f"✗ {f.path.relative_to(ROOT)} : {e}")
            nb_err += 1
    return nb_err


def rendu_html(f: Fiche) -> str:
    corps = markdown.markdown(f.corps, extensions=["fenced_code", "tables", "sane_lists"])
    m = f.meta
    refs = m.get("references") or []
    refs_html = ""
    if refs:
        items = []
        for r in refs:
            r = str(r)
            if r.startswith("http"):
                items.append(f'<li><a href="{html.escape(r)}">{html.escape(r)}</a></li>')
            else:
                items.append(f"<li>{html.escape(r)}</li>")
        refs_html = "<p><strong>Références :</strong></p><ul>" + "".join(items) + "</ul>"
    systemes = ", ".join(map(str, m.get("systemes") or [])) or "—"
    pied = (
        "<hr><p><small>"
        f"<strong>Réf. :</strong> {html.escape(f.id)} · <strong>Niveau :</strong> {m['niveau']} · "
        f"<strong>Systèmes :</strong> {html.escape(systemes)} · <strong>Mise à jour :</strong> {m['maj']}<br>"
        f"<strong>Mots-clés :</strong> {html.escape(', '.join(map(str, m['mots_cles'])))}<br>"
        f'Fiche issue de <a href="{REPO_URL}">glpi-kb-fr</a> — licence {LICENCE}.'
        "</small></p>"
    )
    return corps + refs_html + pied


def categories_chemins(fiches: list[Fiche]) -> list[str]:
    chemins: set[str] = set()
    for f in fiches:
        parties = [p.strip() for p in str(f.meta["categorie"]).split(">")]
        for i in range(1, len(parties) + 1):
            chemins.add(" > ".join(parties[:i]))
    return sorted(chemins, key=lambda c: (c.count(">"), c))


def construire(fiches: list[Fiche], prefixe_niveau: bool) -> None:
    DIST_DIR.mkdir(exist_ok=True)
    (DIST_DIR / "html").mkdir(exist_ok=True)

    # 1. Catégories (à importer en premier dans Data Injection)
    with open(DIST_DIR / "categories.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter=";", quoting=csv.QUOTE_ALL)
        w.writerow(["nom", "parent", "chemin_complet"])
        for chemin in categories_chemins(fiches):
            parties = chemin.split(" > ")
            w.writerow([parties[-1], " > ".join(parties[:-1]), chemin])

    # 2. Fiches pour Data Injection
    with open(DIST_DIR / "glpi-kb-fr.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter=";", quoting=csv.QUOTE_ALL)
        w.writerow(["id", "titre", "categorie", "niveau", "faq", "mots_cles", "contenu_html"])
        for f in fiches:
            m = f.meta
            titre = f"[{m['niveau']}] {m['titre']}" if prefixe_niveau else m["titre"]
            w.writerow([f.id, titre, m["categorie"], m["niveau"], "1" if m["faq"] else "0",
                        ", ".join(map(str, m["mots_cles"])), rendu_html(f)])

    # 3. JSONL pour un RAG hors GLPI (Open WebUI, n8n, AnythingLLM…)
    with open(DIST_DIR / "glpi-kb-fr.jsonl", "w", encoding="utf-8") as fh:
        for f in fiches:
            m = f.meta
            fh.write(json.dumps({
                "id": f.id, "titre": m["titre"], "categorie": m["categorie"],
                "niveau": m["niveau"], "faq": m["faq"], "mots_cles": m["mots_cles"],
                "systemes": m.get("systemes") or [], "maj": m["maj"],
                "contenu_markdown": f.corps, "source": f"{REPO_URL}/blob/main/{f.path.relative_to(ROOT).as_posix()}",
                "licence": LICENCE,
            }, ensure_ascii=False) + "\n")

    # 4. Pages HTML individuelles (aperçu, copier-coller manuel)
    for f in fiches:
        page = (f"<!DOCTYPE html><html lang=\"fr\"><meta charset=\"utf-8\"><title>{html.escape(f.meta['titre'])}</title>"
                f"<body><h1>{html.escape(f.meta['titre'])}</h1>{rendu_html(f)}</body></html>")
        (DIST_DIR / "html" / f"{f.id}.html").write_text(page, encoding="utf-8")

    print(f"✓ {len(fiches)} fiches, {len(categories_chemins(fiches))} catégories → {DIST_DIR.relative_to(ROOT)}/")


def statistiques(fiches: list[Fiche]) -> str:
    lignes = ["| Domaine | N1 | N2 | N3 | Total |", "|---|---:|---:|---:|---:|"]
    total = {"N1": 0, "N2": 0, "N3": 0}
    for pre, (_, racine) in DOMAINES.items():
        cpt = {"N1": 0, "N2": 0, "N3": 0}
        for f in fiches:
            if f.prefixe == pre:
                cpt[f.meta["niveau"]] += 1
        if sum(cpt.values()):
            lignes.append(f"| {racine} | {cpt['N1']} | {cpt['N2']} | {cpt['N3']} | {sum(cpt.values())} |")
            for k in total:
                total[k] += cpt[k]
    lignes.append(f"| **Total** | **{total['N1']}** | **{total['N2']}** | **{total['N3']}** | **{sum(total.values())}** |")
    return "\n".join(lignes)


def nouvelle_fiche(prefixe: str, titre: str) -> Path:
    if prefixe not in DOMAINES:
        sys.exit(f"Domaine inconnu. Choix : {', '.join(DOMAINES)}")
    dossier, racine = DOMAINES[prefixe]
    existants = [int(RE_ID.match(f.id).group(2)) for f in charger_fiches()
                 if f.prefixe == prefixe and RE_ID.match(f.id)]
    nid = f"{prefixe}-{(max(existants) + 1) if existants else 1:03d}"
    modele = (ROOT / "templates" / "fiche.md").read_text(encoding="utf-8")
    contenu = (modele.replace("PREFIXE-000", nid).replace("Titre de la fiche", titre)
               .replace("Catégorie racine", racine).replace("AAAA-MM", dt.date.today().strftime("%Y-%m")))
    chemin = KB_DIR / dossier / f"{nid}-{slugify(titre)}.md"
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(contenu, encoding="utf-8")
    return chemin


# --------------------------------------------------------------------------- API GLPI
class GlpiApi:
    """Client minimal pour l'API REST v1 de GLPI (apirest.php)."""

    def __init__(self, url: str, app_token: str, user_token: str, verify: bool = True):
        import requests  # import tardif : inutile pour lint/build
        self.r = requests.Session()
        self.r.verify = verify
        self.base = url.rstrip("/") + "/apirest.php"
        self.r.headers.update({"App-Token": app_token, "Content-Type": "application/json"})
        rep = self.r.get(f"{self.base}/initSession", headers={"Authorization": f"user_token {user_token}"})
        rep.raise_for_status()
        self.r.headers["Session-Token"] = rep.json()["session_token"]

    def lister(self, itemtype: str) -> list[dict]:
        resultat, debut, pas = [], 0, 500
        while True:
            rep = self.r.get(f"{self.base}/{itemtype}", params={"range": f"{debut}-{debut + pas - 1}", "expand_dropdowns": "false"})
            if rep.status_code not in (200, 206):
                break
            lot = rep.json()
            resultat.extend(lot)
            if rep.status_code == 200 or len(lot) < pas:
                break
            debut += pas
        return resultat

    def creer(self, itemtype: str, data: dict) -> int:
        rep = self.r.post(f"{self.base}/{itemtype}", json={"input": data})
        rep.raise_for_status()
        corps = rep.json()
        return int(corps["id"] if isinstance(corps, dict) else corps[0]["id"])

    def maj(self, itemtype: str, item_id: int, data: dict) -> None:
        rep = self.r.put(f"{self.base}/{itemtype}/{item_id}", json={"input": data})
        rep.raise_for_status()

    def sous_items(self, itemtype: str, item_id: int, sous: str) -> list[dict]:
        rep = self.r.get(f"{self.base}/{itemtype}/{item_id}/{sous}")
        return rep.json() if rep.status_code == 200 else []

    def fermer(self) -> None:
        self.r.get(f"{self.base}/killSession")


def pousser(fiches: list[Fiche], args: argparse.Namespace) -> None:
    url, app, user = os.environ.get("GLPI_URL"), os.environ.get("GLPI_APP_TOKEN"), os.environ.get("GLPI_USER_TOKEN")
    if not (url and app and user):
        sys.exit("Définir GLPI_URL, GLPI_APP_TOKEN et GLPI_USER_TOKEN (voir IMPORT.md).")
    selection = [f for f in fiches if not args.domaine or f.prefixe in args.domaine]
    print(f"{'[SIMULATION] ' if args.dry_run else ''}{len(selection)} fiches à synchroniser vers {url}")
    api = GlpiApi(url, app, user, verify=not args.insecure)
    try:
        # Catégories : complétées par chemin complet
        # GLPI 10 peut renvoyer les textes encodés en HTML (&#62;, &#039;) : on les décode pour comparer
        existantes = {html.unescape(c.get("completename") or ""): c["id"] for c in api.lister("KnowbaseItemCategory")}
        for chemin in categories_chemins(selection):
            if chemin in existantes:
                continue
            parties = chemin.split(" > ")
            parent = existantes.get(" > ".join(parties[:-1]), 0) if len(parties) > 1 else 0
            print(f"  + catégorie {chemin}")
            existantes[chemin] = -1 if args.dry_run else api.creer(
                "KnowbaseItemCategory", {"name": parties[-1], "knowbaseitemcategories_id": parent, "is_recursive": 1})

        # Articles : rapprochés par titre exact
        articles = {html.unescape(a.get("name") or ""): a["id"] for a in api.lister("KnowbaseItem")}
        crees = maj = 0
        for f in selection:
            m = f.meta
            titre = f"[{m['niveau']}] {m['titre']}" if args.prefixe_niveau else m["titre"]
            data = {"name": titre, "answer": rendu_html(f), "is_faq": 1 if m["faq"] else 0}
            if titre in articles:
                maj += 1
                if not args.dry_run:
                    api.maj("KnowbaseItem", articles[titre], data)
                continue
            crees += 1
            print(f"  + {f.id} {titre}")
            if args.dry_run:
                continue
            kid = api.creer("KnowbaseItem", data)
            api.creer("KnowbaseItem_KnowbaseItemCategory",
                      {"knowbaseitems_id": kid, "knowbaseitemcategories_id": existantes[m["categorie"]]})
            # Ciblage : sans cible, l'article reste « non publié »
            api.creer("Entity_KnowbaseItem", {"knowbaseitems_id": kid, "entities_id": args.entite, "is_recursive": 1})
        print(f"✓ {crees} créées, {maj} mises à jour{' (simulation)' if args.dry_run else ''}")
    finally:
        api.fermer()


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    sp.add_parser("lint")
    b = sp.add_parser("build")
    b.add_argument("--prefixe-niveau", action="store_true", help="Préfixer les titres par [N1]/[N2]/[N3]")
    s = sp.add_parser("stats")
    s.add_argument("--markdown", action="store_true")
    n = sp.add_parser("new")
    n.add_argument("domaine")
    n.add_argument("titre")
    pu = sp.add_parser("push")
    pu.add_argument("--dry-run", action="store_true", help="Simuler sans rien écrire dans GLPI")
    pu.add_argument("--domaine", nargs="*", help="Limiter à certains préfixes (ex. LIN DEB)")
    pu.add_argument("--entite", type=int, default=0, help="Entité cible (0 = racine, récursif)")
    pu.add_argument("--prefixe-niveau", action="store_true")
    pu.add_argument("--insecure", action="store_true", help="Ne pas vérifier le certificat TLS (lab uniquement)")
    args = p.parse_args()

    if args.cmd == "new":
        print(f"✓ Fiche créée : {nouvelle_fiche(args.domaine, args.titre).relative_to(ROOT)}")
        return

    fiches = charger_fiches()
    nb_err = verifier(fiches)
    if args.cmd == "lint":
        print(f"{'✗' if nb_err else '✓'} {len(fiches)} fiches analysées, {nb_err} erreur(s)")
        sys.exit(1 if nb_err else 0)
    if nb_err:
        sys.exit(f"✗ {nb_err} erreur(s) : corriger avant de continuer (python tools/kb.py lint)")
    if args.cmd == "build":
        construire(fiches, args.prefixe_niveau)
    elif args.cmd == "stats":
        print(statistiques(fiches))
    elif args.cmd == "push":
        pousser(fiches, args)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
glpi-kb-fr : outil de gestion de la base de connaissances.

Commandes :
  lint                 Vérifie toutes les fiches (métadonnées, sections, doublons, renvois).
  build                Génère dist/ : CSV (GLPI Data Injection + générique), JSONL (RAG),
                       pages HTML, archives Markdown et HTML.
  stats                Affiche le nombre de fiches par domaine et par niveau.
  new DOMAINE "Titre"  Crée une fiche vide avec le prochain identifiant libre.
  push --cible OUTIL   Importe / met à jour les fiches dans un outil ITSM :
                       glpi (défaut), confluence (Jira Service Management), servicenow,
                       zendesk, freshservice, itop.

Exemples :
  python tools/kb.py lint
  python tools/kb.py build
  python tools/kb.py new LIN "Le serveur ne répond plus en SSH"
  python tools/kb.py push --cible glpi --dry-run
  python tools/kb.py push --cible confluence --domaine LIN DEB
  python tools/kb.py push --cible glpi --selection selection.json   (fichier produit par le sélecteur web)
La configuration de chaque outil se fait par variables d'environnement (voir IMPORT.md).
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import html
import json
import re
import sys
import unicodedata
import zipfile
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

# Préfixe d'identifiant -> (dossier, catégorie racine)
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
    "FW": ("24-pare-feu", "Pare-feu"),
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

    @property
    def titre(self) -> str:
        return str(self.meta.get("titre", ""))

    @property
    def categorie(self) -> str:
        return str(self.meta.get("categorie", ""))

    @property
    def chemin_categorie(self) -> list[str]:
        return [p.strip() for p in self.categorie.split(">")]


# --------------------------------------------------------------------------- lecture / vérification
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


def verifier(fiches: list[Fiche], afficher: bool = True) -> int:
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
            if not f.categorie.startswith(racine):
                f.erreurs.append(f"la catégorie doit commencer par « {racine} »")
        if m.get("niveau") not in NIVEAUX:
            f.erreurs.append(f"niveau invalide : {m.get('niveau')!r} (N1, N2 ou N3)")
        if not isinstance(m.get("faq"), bool):
            f.erreurs.append("faq doit valoir true ou false")
        if not isinstance(m.get("mots_cles"), list) or len(m.get("mots_cles") or []) < 2:
            f.erreurs.append("mots_cles : au moins 2 mots-clés")
        if not RE_MAJ.match(str(m.get("maj", ""))):
            f.erreurs.append("maj doit être au format AAAA-MM")
        if len(f.titre) > 160:
            f.erreurs.append("titre trop long (> 160 caractères, limite de certains outils ITSM)")
        for section in SECTIONS_OBLIGATOIRES:
            if section not in f.corps:
                f.erreurs.append(f"section manquante : {section}")
        if len(f.corps.split()) < 60:
            f.erreurs.append("fiche trop courte (< 60 mots)")
        if f.id in ids:
            f.erreurs.append(f"id en double avec {ids[f.id].relative_to(ROOT)}")
        ids.setdefault(f.id, f.path)
        cle_titre = f.titre.strip().lower()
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
            if afficher:
                print(f"✗ {f.path.relative_to(ROOT)} : {e}")
            nb_err += 1
    return nb_err


# --------------------------------------------------------------------------- rendus
def _pied(f: Fiche, br: str, hr: str) -> str:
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
    return refs_html + (
        f"{hr}<p><small>"
        f"<strong>Réf. :</strong> {html.escape(f.id)} · <strong>Niveau :</strong> {m['niveau']} · "
        f"<strong>Systèmes :</strong> {html.escape(systemes)} · <strong>Mise à jour :</strong> {m['maj']}{br}"
        f"<strong>Mots-clés :</strong> {html.escape(', '.join(map(str, m['mots_cles'])))}{br}"
        f'Fiche issue de <a href="{REPO_URL}">glpi-kb-fr</a> — licence {LICENCE}.'
        "</small></p>"
    )


_RE_ITEM = re.compile(r"^\s*([-*+]|\d+\.)\s")


def preparer_markdown(texte: str) -> str:
    """Ajoute la ligne vide qu'exige Python-Markdown avant une liste qui suit directement un paragraphe."""
    lignes, sortie, bloc_code = texte.split("\n"), [], False
    for i, ligne in enumerate(lignes):
        if ligne.lstrip().startswith("```"):
            bloc_code = not bloc_code
        precedente = lignes[i - 1] if i else ""
        if (not bloc_code and i and _RE_ITEM.match(ligne) and precedente.strip()
                and not _RE_ITEM.match(precedente) and not precedente.startswith((" ", "\t", "|"))
                and not precedente.lstrip().startswith("```")):
            sortie.append("")
        sortie.append(ligne)
    return "\n".join(sortie)


def rendu_html(f: Fiche) -> str:
    """HTML classique (GLPI, Zendesk, Freshservice, ServiceNow, iTop, pages statiques)."""
    corps = markdown.markdown(preparer_markdown(f.corps), extensions=["fenced_code", "tables", "sane_lists"])
    return corps + _pied(f, "<br>", "<hr>")


def rendu_xhtml(f: Fiche) -> str:
    """XHTML bien formé (base du format de stockage Confluence)."""
    corps = markdown.markdown(preparer_markdown(f.corps), extensions=["fenced_code", "tables", "sane_lists"], output_format="xhtml")
    return corps + _pied(f, "<br />", "<hr />")


_RE_CODE = re.compile(r'<pre><code(?: class="language-([\w+-]+)")?>(.*?)</code></pre>', re.S)
_LANGAGES_CONFLUENCE = {"bash": "bash", "sh": "bash", "powershell": "powershell", "cmd": "text", "yaml": "yaml",
                        "json": "json", "sql": "sql", "python": "py", "hcl": "text", "dockerfile": "text",
                        "nginx": "text", "vcl": "text", "kusto": "text", "ini": "text", "text": "text"}


def rendu_confluence(f: Fiche) -> str:
    """Format de stockage Confluence : XHTML + macros « code » pour les blocs de commandes."""
    def macro(m: re.Match) -> str:
        lang = _LANGAGES_CONFLUENCE.get((m.group(1) or "text").lower(), "text")
        code = html.unescape(m.group(2)).rstrip("\n").replace("]]>", "]]]]><![CDATA[>")
        return ('<ac:structured-macro ac:name="code"><ac:parameter ac:name="language">'
                f'{lang}</ac:parameter><ac:plain-text-body><![CDATA[{code}]]></ac:plain-text-body>'
                '</ac:structured-macro>')
    return _RE_CODE.sub(macro, rendu_xhtml(f))


def resume(f: Fiche, maxlen: int = 250) -> str:
    """Résumé en texte brut : premier paragraphe de la section Symptômes."""
    m = re.search(r"## Symptômes\s*\n+(.+?)(?:\n\s*\n|$)", f.corps, re.S)
    texte = m.group(1) if m else f.titre
    texte = re.sub(r"[`*_>#]", "", texte)
    texte = re.sub(r"\s+", " ", texte).strip()
    return texte if len(texte) <= maxlen else texte[: maxlen - 1].rsplit(" ", 1)[0] + "…"


def etiquettes(f: Fiche) -> list[str]:
    """Étiquettes sans espace (Confluence, Zendesk, Freshservice)."""
    e = ["glpi-kb-fr", f.prefixe.lower(), f"niveau-{f.meta['niveau'].lower()}"]
    if f.meta.get("faq"):
        e.append("faq")
    return e


def categories_chemins(fiches: list[Fiche]) -> list[str]:
    chemins: set[str] = set()
    for f in fiches:
        parties = f.chemin_categorie
        for i in range(1, len(parties) + 1):
            chemins.add(" > ".join(parties[:i]))
    return sorted(chemins, key=lambda c: (c.count(">"), c))


# --------------------------------------------------------------------------- exports
def construire(fiches: list[Fiche], prefixe_niveau: bool) -> None:
    DIST_DIR.mkdir(exist_ok=True)
    (DIST_DIR / "html").mkdir(exist_ok=True)

    # 1. Catégories (à importer en premier dans GLPI Data Injection)
    with open(DIST_DIR / "categories.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter=";", quoting=csv.QUOTE_ALL)
        w.writerow(["nom", "parent", "chemin_complet"])
        for chemin in categories_chemins(fiches):
            parties = chemin.split(" > ")
            w.writerow([parties[-1], " > ".join(parties[:-1]), chemin])

    # 2. Fiches pour GLPI Data Injection
    with open(DIST_DIR / "glpi-kb-fr.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter=";", quoting=csv.QUOTE_ALL)
        w.writerow(["id", "titre", "categorie", "niveau", "faq", "mots_cles", "contenu_html"])
        for f in fiches:
            m = f.meta
            titre = f"[{m['niveau']}] {f.titre}" if prefixe_niveau else f.titre
            w.writerow([f.id, titre, f.categorie, m["niveau"], "1" if m["faq"] else "0",
                        ", ".join(map(str, m["mots_cles"])), rendu_html(f)])

    # 3. CSV générique (import CSV de n'importe quel outil : ServiceNow, Freshservice, TOPdesk, etc.)
    with open(DIST_DIR / "kb-generique.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh, delimiter=",", quoting=csv.QUOTE_ALL)
        w.writerow(["id", "titre", "categorie", "sous_categorie", "chemin_categorie", "niveau", "faq",
                    "mots_cles", "etiquettes", "resume", "contenu_html", "contenu_markdown", "maj", "source"])
        for f in fiches:
            c = f.chemin_categorie
            w.writerow([f.id, f.titre, c[0], " > ".join(c[1:]), f.categorie, f.meta["niveau"],
                        "oui" if f.meta["faq"] else "non", ", ".join(map(str, f.meta["mots_cles"])),
                        " ".join(etiquettes(f)), resume(f), rendu_html(f), f.corps, f.meta["maj"],
                        f"{REPO_URL}/blob/main/{f.path.relative_to(ROOT).as_posix()}"])

    # 4. JSONL pour un RAG hors outil ITSM (Open WebUI, n8n, AnythingLLM…)
    with open(DIST_DIR / "glpi-kb-fr.jsonl", "w", encoding="utf-8") as fh:
        for f in fiches:
            m = f.meta
            fh.write(json.dumps({
                "id": f.id, "titre": f.titre, "categorie": f.categorie, "niveau": m["niveau"],
                "faq": m["faq"], "mots_cles": [str(k) for k in m["mots_cles"]], "systemes": [str(x) for x in (m.get("systemes") or [])],
                "maj": m["maj"], "resume": resume(f), "contenu_markdown": f.corps,
                "source": f"{REPO_URL}/blob/main/{f.path.relative_to(ROOT).as_posix()}", "licence": LICENCE,
            }, ensure_ascii=False) + "\n")

    # 5. Pages HTML individuelles + index (consultation, wiki, intranet)
    for f in fiches:
        page = (f"<!DOCTYPE html><html lang=\"fr\"><meta charset=\"utf-8\"><title>{html.escape(f.titre)}</title>"
                f"<body><p><a href=\"index.html\">← Index</a> · {html.escape(f.categorie)}</p>"
                f"<h1>{html.escape(f.titre)}</h1>{rendu_html(f)}</body></html>")
        (DIST_DIR / "html" / f"{f.id}.html").write_text(page, encoding="utf-8")
    index, courant = ["<!DOCTYPE html><html lang=\"fr\"><meta charset=\"utf-8\"><title>glpi-kb-fr</title><body>",
                      f"<h1>glpi-kb-fr — {len(fiches)} fiches</h1>"], None
    for f in sorted(fiches, key=lambda x: (x.categorie, x.titre)):
        if f.categorie != courant:
            index.append(("</ul>" if courant else "") + f"<h2>{html.escape(f.categorie)}</h2><ul>")
            courant = f.categorie
        index.append(f'<li><a href="{f.id}.html">{html.escape(f.titre)}</a> <small>({f.meta["niveau"]})</small></li>')
    index.append("</ul></body></html>")
    (DIST_DIR / "html" / "index.html").write_text("".join(index), encoding="utf-8")

    # 6. Archives prêtes à importer dans un wiki (Wiki.js, BookStack, Outline, MkDocs…) ou un intranet
    with zipfile.ZipFile(DIST_DIR / "glpi-kb-fr-markdown.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in fiches:
            dossier = "/".join(slugify(p, 40) for p in f.chemin_categorie)
            z.writestr(f"glpi-kb-fr/{dossier}/{f.path.name}", f.path.read_text(encoding="utf-8"))
        z.write(ROOT / "LICENSE", "glpi-kb-fr/LICENSE")
    with zipfile.ZipFile(DIST_DIR / "glpi-kb-fr-html.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted((DIST_DIR / "html").glob("*.html")):
            z.write(p, f"glpi-kb-fr-html/{p.name}")
        z.write(ROOT / "LICENSE", "glpi-kb-fr-html/LICENSE")

    # 7. Sélecteur web autonome (un seul fichier HTML, données intégrées)
    construire_selecteur(fiches)

    print(f"✓ {len(fiches)} fiches, {len(categories_chemins(fiches))} catégories → {DIST_DIR.relative_to(ROOT)}/")


def construire_selecteur(fiches: list[Fiche]) -> Path:
    """Page HTML autonome pour choisir ses fiches par domaine, technologie et niveau, puis exporter."""
    donnees = {
        "genere": dt.date.today().isoformat(), "repo": REPO_URL, "licence": LICENCE,
        "fiches": [{
            "id": f.id, "t": f.titre, "c": f.categorie, "n": f.meta["niveau"], "q": bool(f.meta["faq"]),
            "k": [str(k) for k in f.meta["mots_cles"]], "s": [str(x) for x in (f.meta.get("systemes") or [])],
            "m": str(f.meta["maj"]), "u": resume(f), "e": etiquettes(f), "h": rendu_html(f),
            "raw": f.path.read_text(encoding="utf-8"),
            "zp": "glpi-kb-fr/" + "/".join(slugify(p, 40) for p in f.chemin_categorie) + "/" + f.path.name,
            "src": f"{REPO_URL}/blob/main/{f.path.relative_to(ROOT).as_posix()}",
        } for f in fiches],
    }
    js = json.dumps(donnees, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    modele = (ROOT / "site" / "selecteur.html").read_text(encoding="utf-8")
    page = modele.replace("__KB_DATA__", js, 1)
    (DIST_DIR / "selecteur").mkdir(parents=True, exist_ok=True)
    (DIST_DIR / "selecteur" / "index.html").write_text(page, encoding="utf-8")
    (DIST_DIR / "glpi-kb-fr-selecteur.html").write_text(page, encoding="utf-8")
    return DIST_DIR / "glpi-kb-fr-selecteur.html"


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


# --------------------------------------------------------------------------- CLI
def main(argv: list[str] | None = None) -> None:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from connecteurs import CONNECTEURS, pousser  # noqa: E402

    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    sp.add_parser("lint")
    b = sp.add_parser("build")
    b.add_argument("--prefixe-niveau", action="store_true", help="Préfixer les titres GLPI par [N1]/[N2]/[N3]")
    sp.add_parser("stats")
    n = sp.add_parser("new")
    n.add_argument("domaine")
    n.add_argument("titre")
    pu = sp.add_parser("push", help="Importer dans un outil ITSM")
    pu.add_argument("--cible", choices=sorted(CONNECTEURS), default="glpi", help="Outil cible (défaut : glpi)")
    pu.add_argument("--dry-run", action="store_true", help="Simuler sans rien écrire")
    pu.add_argument("--domaine", nargs="*", help="Limiter à certains préfixes (ex. LIN DEB)")
    pu.add_argument("--niveau", nargs="*", choices=sorted(NIVEAUX), help="Limiter à certains niveaux (ex. N1 N2)")
    pu.add_argument("--selection", help="Fichier selection.json produit par le sélecteur web")
    pu.add_argument("--brouillon", action="store_true", help="Créer les articles en brouillon (non publiés)")
    pu.add_argument("--prefixe-niveau", action="store_true", help="Titres préfixés par [N1]/[N2]/[N3]")
    pu.add_argument("--entite", type=int, default=0, help="GLPI : entité cible (0 = racine, récursif)")
    pu.add_argument("--insecure", action="store_true", help="Ne pas vérifier le certificat TLS (lab uniquement)")
    args = p.parse_args(argv)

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

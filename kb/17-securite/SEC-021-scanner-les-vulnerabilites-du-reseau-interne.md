---
id: SEC-021
titre: "Scanner les vulnérabilités du réseau interne"
categorie: "Sécurité et réponse à incident > Gestion des vulnérabilités"
niveau: N3
faq: false
mots_cles: [scan de vulnérabilités, Greenbone, OpenVAS, nmap, CVE, priorisation, CVSS, EPSS]
systemes: [Greenbone Community Edition, nmap, Linux]
references: ["https://greenbone.github.io/docs/latest/", "https://nmap.org/book/man.html", "https://www.cisa.gov/known-exploited-vulnerabilities-catalog"]
maj: 2026-12
---

## Symptômes

L'organisation ne sait pas quelles machines exposent des services vulnérables ou obsolètes ; un audit demande un scan régulier.

## Diagnostic

1. **Autorisation écrite** de la direction avant tout scan (un scan peut perturber certains équipements anciens) ; prévenir les équipes.
2. Découverte des services d'un réseau :

```bash
nmap -sV -T3 --top-ports 1000 -oA scan-vlan30 10.0.30.0/24
```

3. Scan de vulnérabilités authentifié ou non avec Greenbone (OpenVAS), en commençant par un petit périmètre hors heures de production.

## Résolution

1. **Prioriser** : vulnérabilités exploitées activement (catalogue KEV de la CISA), exposées sur Internet, sur des systèmes critiques, avant le seul score CVSS.
2. Corriger (mise à jour, configuration, retrait du service), ou documenter une mesure compensatoire.
3. Équipements non maintenus (fin de vie) : plan de remplacement et isolement réseau.
4. Planifier un scan récurrent (mensuel) et suivre l'évolution.

## Vérification

Le scan suivant ne montre plus les vulnérabilités critiques corrigées ; le rapport est archivé.

## Escalader si

Vulnérabilité critique exploitée sur un service exposé : procédure de correction d'urgence (SEC-008).

---
id: LIN-040
titre: "Faire confiance à l'autorité de certification interne sur un serveur Linux"
categorie: "Linux > Certificats"
niveau: N2
faq: false
mots_cles: [certificat, autorité interne, CA, update-ca-certificates, update-ca-trust, SSL certificate problem, curl]
systemes: [Debian, Ubuntu, RHEL, Rocky Linux]
references: ["https://manpages.debian.org/update-ca-certificates", "https://www.redhat.com/sysadmin/configure-ca-trust-list"]
maj: 2026-12
---

## Symptômes

`curl`, `apt`, `git` ou une application affichent « SSL certificate problem: unable to get local issuer certificate » en contactant un serveur interne (ou à travers l'inspection SSL du pare-feu, FW-013).

## Diagnostic

```bash
openssl s_client -connect srv-interne.entreprise.local:443 -showcerts </dev/null
```

Repérer l'autorité émettrice (`issuer`) : il faut ajouter son certificat (format PEM) au magasin du système.

## Résolution

**Debian / Ubuntu** (le fichier doit avoir l'extension `.crt`) :

```bash
cp ca-interne.pem /usr/local/share/ca-certificates/ca-interne.crt
update-ca-certificates
```

**RHEL et dérivés** :

```bash
cp ca-interne.pem /etc/pki/ca-trust/source/anchors/
update-ca-trust
```

Applications qui ont leur propre magasin :
- Python `requests` : `export REQUESTS_CA_BUNDLE=/etc/ssl/certs/ca-certificates.crt` (Debian) ;
- Java : importer avec `keytool` dans le magasin de la JVM ;
- Node.js : `NODE_EXTRA_CA_CERTS=/chemin/ca-interne.pem`.

## Vérification

`curl https://srv-interne.entreprise.local` répond sans erreur de certificat.

## Escalader si

Ne jamais désactiver la vérification des certificats (`-k`, `verify=False`) en production pour contourner le problème.

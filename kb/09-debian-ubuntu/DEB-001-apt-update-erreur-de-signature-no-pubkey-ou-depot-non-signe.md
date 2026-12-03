---
id: DEB-001
titre: "apt update : erreur de signature « NO_PUBKEY » ou dépôt non signé"
categorie: "Debian et Ubuntu > APT"
niveau: N2
faq: false
mots_cles: [NO_PUBKEY, GPG error, apt-key deprecated, signed-by, keyrings, The repository is not signed]
systemes: [Debian 12/13, Ubuntu 22.04/24.04]
references: ["man sources.list", "man apt-secure"]
maj: 2026-12
---

## Symptômes

```
W: GPG error: https://depot.exemple.com stable InRelease: The following signatures couldn't be verified because the public key is not available: NO_PUBKEY 1234ABCD5678EF90
E: The repository '…' is not signed.
```

## Diagnostic

1. Identifier le dépôt concerné dans `/etc/apt/sources.list` et `/etc/apt/sources.list.d/`.
2. La clé a-t-elle expiré ou été renouvelée par l'éditeur ? Consulter sa documentation d'installation.
3. `apt-key` est obsolète : les clés doivent être dans `/etc/apt/keyrings/` et référencées par `signed-by`.

## Résolution

1. Télécharger la clé officielle de l'éditeur (URL donnée dans sa documentation) au bon format :

```bash
install -d -m 0755 /etc/apt/keyrings
curl -fsSL https://depot.exemple.com/gpg.key | gpg --dearmor -o /etc/apt/keyrings/exemple.gpg
```

2. Référencer la clé dans la source (format deb822 recommandé, `/etc/apt/sources.list.d/exemple.sources`) :

```
Types: deb
URIs: https://depot.exemple.com/debian
Suites: stable
Components: main
Signed-By: /etc/apt/keyrings/exemple.gpg
```

3. `apt update`.

Ne jamais contourner avec `[trusted=yes]` ou `--allow-unauthenticated` : la signature garantit que les paquets n'ont pas été modifiés.

## Vérification

`apt update` se termine sans avertissement GPG.

## Escalader si

L'éditeur ne publie plus de clé valide (dépôt abandonné) : retirer le dépôt et trouver une alternative maintenue.

---
id: DOCK-006
titre: "Résolution DNS ou accès Internet impossible depuis un conteneur"
categorie: "Conteneurs (Docker / Podman) > Réseau"
niveau: N3
faq: false
mots_cles: [DNS conteneur, Temporary failure resolving, apt update conteneur, daemon.json dns, proxy Docker, 127.0.0.53]
systemes: [Docker Engine]
references: ["/etc/docker/daemon.json"]
maj: 2026-12
---

## Symptômes

Pendant un build ou dans un conteneur : `Temporary failure resolving 'deb.debian.org'`, `pip`/`npm` qui n'arrivent pas à télécharger.

## Diagnostic

```bash
docker run --rm busybox nslookup deb.debian.org
docker run --rm busybox cat /etc/resolv.conf
cat /etc/resolv.conf            # sur l'hôte : 127.0.0.53 (systemd-resolved) ?
```

## Causes probables

- L'hôte utilise un résolveur local (`127.0.0.53`) inaccessible depuis le conteneur ; Docker bascule alors sur des DNS publics souvent bloqués en entreprise.
- Proxy d'entreprise obligatoire non configuré pour le démon ou les builds.
- Pare-feu qui bloque le transfert (forwarding) ou le NAT des réseaux Docker (règles nftables réécrites).

## Résolution

1. Définir les DNS internes pour Docker dans `/etc/docker/daemon.json`, puis `systemctl restart docker` :

```json
{ "dns": ["10.0.0.10", "10.0.0.11"] }
```

2. Proxy : pour le démon (pull d'images), créer un *drop-in* systemd avec `Environment="HTTPS_PROXY=http://proxy:3128" "NO_PROXY=localhost,.entreprise.local"` ; pour les builds, `--build-arg HTTPS_PROXY=…` ; pour les conteneurs, `~/.docker/config.json` (section `proxies`).
3. Vérifier que `net.ipv4.ip_forward=1` et que le pare-feu de l'hôte ne bloque pas les réseaux Docker (après un rechargement de règles, redémarrer Docker pour recréer ses chaînes).

## Vérification

`docker run --rm busybox nslookup deb.debian.org` répond et les builds téléchargent leurs dépendances.

## Escalader si

Proxy avec inspection TLS : ajouter le certificat de l'AC du proxy dans les images (ou dans le système de l'hôte pour les pulls).

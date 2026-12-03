---
id: DOCK-009
titre: "Le démon Docker ne démarre plus"
categorie: "Conteneurs (Docker / Podman) > Exécution"
niveau: N3
faq: false
mots_cles: [dockerd, docker.service failed, daemon.json invalide, Cannot connect to the Docker daemon, containerd, overlay2]
systemes: [Docker Engine]
references: ["journalctl -u docker", "dockerd --validate"]
maj: 2026-12
---

## Symptômes

`Cannot connect to the Docker daemon at unix:///var/run/docker.sock. Is the docker daemon running?` ; `systemctl status docker` en échec.

## Diagnostic

```bash
journalctl -u docker -n 50 --no-pager
systemctl status containerd
dockerd --validate --config-file /etc/docker/daemon.json    # vérifie la syntaxe (versions récentes)
df -h /var/lib/docker
```

## Causes probables

- `daemon.json` invalide (virgule en trop, option inconnue, option en double avec un paramètre de l'unité systemd comme `-H`).
- Disque plein.
- `containerd` arrêté ou incompatible après une mise à jour partielle.
- Pilote de stockage incompatible après changement de noyau ou de système de fichiers.

## Résolution

1. Corriger `daemon.json` (le valider avec `python3 -m json.tool /etc/docker/daemon.json`).
2. Libérer de l'espace (DOCK-002 ne fonctionne pas sans démon : nettoyer les journaux et le système d'abord).
3. Redémarrer dans l'ordre : `systemctl restart containerd docker`.
4. Mettre à jour l'ensemble des paquets Docker de façon cohérente (`docker-ce`, `docker-ce-cli`, `containerd.io`).
5. Utilisateur non root : `Got permission denied … docker.sock` → l'ajouter au groupe `docker` (équivalent à des droits root sur l'hôte : à réserver aux administrateurs).

## Vérification

`docker info` répond et les conteneurs avec `restart: unless-stopped` redémarrent.

## Escalader si

Corruption de `/var/lib/docker` : restaurer les volumes depuis sauvegarde et recréer les conteneurs à partir des fichiers Compose.

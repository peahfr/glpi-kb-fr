---
id: DOCK-013
titre: "Podman sans root : port inférieur à 1024 refusé ou conteneur arrêté à la déconnexion"
categorie: "Conteneurs (Docker / Podman) > Podman"
niveau: N2
faq: false
mots_cles: [Podman, rootless, port 80, ip_unprivileged_port_start, loginctl enable-linger, Quadlet, systemd]
systemes: [Podman 4 / 5, RHEL, Fedora, Debian]
references: ["https://docs.podman.io", "https://docs.podman.io/en/latest/markdown/podman-systemd.unit.5.html"]
maj: 2026-12
---

## Symptômes

En mode sans root, `podman run -p 80:80` échoue (« permission denied ») ; ou les conteneurs s'arrêtent quand l'utilisateur se déconnecte de sa session SSH.

## Diagnostic

1. Un utilisateur non root ne peut pas, par défaut, écouter sur un port inférieur à 1024.
2. Sans *linger*, systemd arrête les services de l'utilisateur à la fin de sa dernière session.

## Résolution

1. Ports : publier un port élevé (`-p 8080:80`) derrière un reverse proxy, ou abaisser le seuil des ports privilégiés :

```bash
echo "net.ipv4.ip_unprivileged_port_start=80" > /etc/sysctl.d/90-podman-ports.conf
sysctl --system
```

2. Persistance : `loginctl enable-linger <utilisateur>`.
3. Démarrage automatique : décrire le conteneur dans une unité **Quadlet** (`~/.config/containers/systemd/app.container`), puis :

```bash
systemctl --user daemon-reload
systemctl --user start app.service
```

## Vérification

Le conteneur reste actif après déconnexion et redémarre au démarrage du serveur.

## Escalader si

Besoin d'accès réseau avancé (adresses dédiées, VLAN) : envisager le mode root avec un compte de service dédié.

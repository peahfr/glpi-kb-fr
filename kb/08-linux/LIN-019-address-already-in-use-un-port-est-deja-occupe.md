---
id: LIN-019
titre: "« Address already in use » : un port est déjà occupé"
categorie: "Linux > Réseau"
niveau: N2
faq: false
mots_cles: [Address already in use, port occupé, ss -tlnp, bind failed, lsof -i, port 80]
systemes: [Debian, Ubuntu, RHEL]
references: ["man ss"]
maj: 2026-12
---

## Symptômes

Un service refuse de démarrer : `bind() to 0.0.0.0:80 failed (98: Address already in use)`.

## Diagnostic

```bash
ss -tlnp | grep ':80 '          # TCP en écoute avec le processus
ss -ulnp | grep ':53 '          # UDP
lsof -i :80
```

## Causes probables

- Deux serveurs web installés (Apache et nginx) qui veulent le même port.
- Ancienne instance du service toujours en vie (processus orphelin).
- Conteneur Docker qui publie déjà le port.
- `systemd-resolved` qui occupe le port 53 (installation d'un serveur DNS).

## Résolution

1. Arrêter/désactiver le service en trop : `systemctl disable --now apache2`.
2. Processus orphelin : `kill <PID>` (puis `kill -9` seulement en dernier recours).
3. Changer le port de l'une des applications.
4. Port 53 et systemd-resolved : `DNSStubListener=no` dans `/etc/systemd/resolved.conf`, puis `systemctl restart systemd-resolved`.

## Vérification

`ss -tlnp` montre le bon processus sur le port et le service démarre.

## Escalader si

Le port est occupé par un processus inconnu : vérifier qu'il ne s'agit pas d'un programme malveillant (SEC-012).

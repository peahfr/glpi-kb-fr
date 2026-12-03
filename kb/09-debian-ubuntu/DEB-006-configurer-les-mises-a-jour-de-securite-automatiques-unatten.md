---
id: DEB-006
titre: "Configurer les mises à jour de sécurité automatiques (unattended-upgrades)"
categorie: "Debian et Ubuntu > Maintenance"
niveau: N2
faq: false
mots_cles: [unattended-upgrades, mises à jour automatiques, sécurité, redémarrage automatique, 50unattended-upgrades]
systemes: [Debian, Ubuntu]
references: ["/etc/apt/apt.conf.d/50unattended-upgrades"]
maj: 2026-12
---

## Symptômes

Serveurs en retard de correctifs de sécurité, appliqués à la main de façon irrégulière.

## Diagnostic

```bash
dpkg -l unattended-upgrades
cat /etc/apt/apt.conf.d/20auto-upgrades
unattended-upgrade --dry-run --debug | tail -30
```

## Résolution

1. Installer et activer :

```bash
apt install unattended-upgrades apt-listchanges
dpkg-reconfigure -plow unattended-upgrades
```

2. Ajuster `/etc/apt/apt.conf.d/50unattended-upgrades` :

```
Unattended-Upgrade::Mail "admin@entreprise.fr";
Unattended-Upgrade::MailReport "on-change";
Unattended-Upgrade::Remove-Unused-Kernel-Packages "true";
Unattended-Upgrade::Automatic-Reboot "false";       // ou "true" avec une heure :
// Unattended-Upgrade::Automatic-Reboot-Time "03:30";
Unattended-Upgrade::Package-Blacklist { "mariadb-server"; };   // paquets à mettre à jour manuellement
```

3. Par défaut seules les **mises à jour de sécurité** sont appliquées (origine `-security`), ce qui limite le risque.
4. Pour un envoi de mail, un MTA local doit fonctionner (ou utiliser la supervision à la place).

## Vérification

`/var/log/unattended-upgrades/unattended-upgrades.log` montre des exécutions quotidiennes.

## Escalader si

Serveur critique où un redémarrage de service non planifié est inacceptable : préférer une fenêtre de maintenance pilotée (Ansible, IAC).

---
id: LIN-021
titre: "SELinux ou AppArmor bloque une application"
categorie: "Linux > Sécurité"
niveau: N2
faq: false
mots_cles: [SELinux, AppArmor, avc denied, audit2why, restorecon, setsebool, semanage, aa-status]
systemes: [RHEL 9, Rocky, Alma, Ubuntu, Debian]
references: ["man audit2why", "man semanage", "man aa-status"]
maj: 2026-12
---

## Symptômes

Droits Unix corrects mais accès refusé ; nginx/httpd ne peut pas se connecter à un backend ou lire un répertoire ; application qui ne démarre pas sur un port non standard.

## Diagnostic

**SELinux (RHEL et dérivés) :**

```bash
getenforce
ausearch -m avc -ts recent | audit2why
ls -Z /srv/site
```

**AppArmor (Ubuntu, Debian) :**

```bash
aa-status
journalctl -k | grep -i apparmor | grep DENIED
```

## Résolution

**SELinux** — corriger le contexte plutôt que désactiver :

```bash
semanage fcontext -a -t httpd_sys_content_t "/srv/site(/.*)?"
restorecon -Rv /srv/site
setsebool -P httpd_can_network_connect on      # reverse proxy vers un backend
semanage port -a -t http_port_t -p tcp 8081    # port non standard
```

En diagnostic seulement : `setenforce 0` (permissif, temporaire) pour confirmer que SELinux est en cause, puis `setenforce 1`.

**AppArmor** — adapter le profil dans `/etc/apparmor.d/` (ou `local/`), puis `apparmor_parser -r /etc/apparmor.d/<profil>` ; en diagnostic : `aa-complain <profil>`.

## Vérification

Plus de nouveaux refus (`avc: denied` / `DENIED`) et l'application fonctionne en mode *enforcing*.

## Escalader si

Application tierce sans politique adaptée : générer un module ciblé avec `audit2allow -M` après revue des règles proposées.

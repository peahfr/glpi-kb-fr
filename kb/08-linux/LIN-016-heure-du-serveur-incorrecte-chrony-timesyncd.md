---
id: LIN-016
titre: "Heure du serveur incorrecte (chrony / timesyncd)"
categorie: "Linux > Système"
niveau: N2
faq: false
mots_cles: [NTP, chrony, timedatectl, systemd-timesyncd, heure fausse, fuseau horaire, décalage]
systemes: [Debian, Ubuntu, RHEL]
references: ["man timedatectl", "man chronyc"]
maj: 2026-12
---

## Symptômes

Horodatage des journaux faux, erreurs TLS (« certificate is not yet valid »), échecs Kerberos/2FA TOTP, APT qui refuse les dépôts (DEB-011).

## Diagnostic

```bash
timedatectl                        # "System clock synchronized: yes" ? fuseau ?
chronyc tracking                   # si chrony
chronyc sources -v
timedatectl timesync-status        # si systemd-timesyncd
```

## Résolution

1. Fuseau : `timedatectl set-timezone Europe/Paris`.
2. Avec **chrony** (`/etc/chrony/chrony.conf` ou `/etc/chrony.conf`) : déclarer les serveurs internes ou publics, puis redémarrer :

```
server ntp.entreprise.local iburst
pool 0.fr.pool.ntp.org iburst
```

   Correction immédiate d'un gros écart : `chronyc makestep`.
3. Avec **systemd-timesyncd** : `NTP=ntp.entreprise.local` dans `/etc/systemd/timesyncd.conf`, puis `systemctl restart systemd-timesyncd`.
4. Vérifier que le flux UDP 123 sortant est autorisé.
5. Ne pas faire tourner deux clients NTP en même temps.

## Vérification

`timedatectl` affiche « synchronized: yes » et `chronyc tracking` un écart de quelques millisecondes.

## Escalader si

Aucun serveur NTP joignable : ouverture de flux UDP 123 vers une source interne.

---
id: LIN-012
titre: "SSH : la connexion met plusieurs secondes à s'établir"
categorie: "Linux > SSH"
niveau: N2
faq: false
mots_cles: [SSH lent, UseDNS, GSSAPIAuthentication, résolution inverse, connexion lente, ssh -v]
systemes: [Debian, Ubuntu, RHEL, OpenSSH]
references: ["man sshd_config"]
maj: 2026-12
---

## Symptômes

L'invite de mot de passe ou le shell n'apparaît qu'après 10 à 30 secondes.

## Diagnostic

`ssh -vvv utilisateur@serveur` : repérer l'étape où la connexion marque une pause (souvent après `SSH2_MSG_SERVICE_ACCEPT` ou autour de `gssapi-with-mic`).

## Causes probables

- Le serveur tente une **résolution DNS inverse** de l'adresse du client et attend l'expiration (DNS inaccessible).
- Tentative d'authentification **GSSAPI/Kerberos** sans infrastructure Kerberos.
- Scripts de connexion lents (`.bashrc`, message du jour dynamique, montage réseau dans le profil).

## Résolution

1. Corriger d'abord le DNS du serveur (`/etc/resolv.conf`, LIN-028) : c'est la vraie cause.
2. Ou désactiver les vérifications inutiles dans `/etc/ssh/sshd_config` (ou un fichier dans `/etc/ssh/sshd_config.d/`) :

```
UseDNS no
GSSAPIAuthentication no
```

3. Valider et recharger : `sshd -t && systemctl reload ssh` (`sshd` sur RHEL).
4. Côté client, pour un serveur précis : `ssh -o GSSAPIAuthentication=no …` ou dans `~/.ssh/config`.

## Vérification

La connexion s'établit en moins d'une seconde.

## Escalader si

Lenteur persistante après connexion : problème de charge du serveur (LIN-008) ou de réseau (NET-018).

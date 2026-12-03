---
id: LIN-011
titre: "SSH : « Permission denied (publickey) »"
categorie: "Linux > SSH"
niveau: N2
faq: false
mots_cles: [SSH, Permission denied publickey, authorized_keys, clé SSH, droits .ssh, ssh -v, PubkeyAuthentication]
systemes: [Debian, Ubuntu, RHEL, OpenSSH]
references: ["man sshd_config", "ssh -vvv"]
maj: 2026-12
---

## Symptômes

`Permission denied (publickey).` à la connexion SSH.

## Diagnostic

Côté client : `ssh -v utilisateur@serveur` — vérifier quelles clés sont proposées (`Offering public key`) et la réponse du serveur.

Côté serveur (via une autre session ou la console) :

```bash
journalctl -u ssh -n 50          # "sshd" sur RHEL ; ou tail /var/log/auth.log
ls -ld ~utilisateur ~utilisateur/.ssh ~utilisateur/.ssh/authorized_keys
```

## Causes probables

- Clé publique absente ou mal copiée (retour à la ligne, mauvais utilisateur).
- **Droits trop ouverts** : sshd refuse si le répertoire personnel, `.ssh` ou `authorized_keys` sont accessibles en écriture par d'autres (message `Authentication refused: bad ownership or modes`).
- Mauvaise clé proposée par le client, ou agent SSH avec trop de clés (`Too many authentication failures`).
- Utilisateur non autorisé (`AllowUsers` / `AllowGroups`), type de clé refusé (ancienne clé RSA SHA-1/DSA).

## Résolution

1. Copier la clé : `ssh-copy-id -i ~/.ssh/id_ed25519.pub utilisateur@serveur`.
2. Corriger les droits sur le serveur :

```bash
chmod go-w ~utilisateur
chmod 700 ~utilisateur/.ssh
chmod 600 ~utilisateur/.ssh/authorized_keys
chown -R utilisateur: ~utilisateur/.ssh
```

3. Préciser la clé côté client : `ssh -i ~/.ssh/id_ed25519 -o IdentitiesOnly=yes utilisateur@serveur`.
4. Générer une clé moderne si besoin : `ssh-keygen -t ed25519`.
5. SELinux (RHEL) : `restorecon -Rv ~utilisateur/.ssh`.

## Vérification

La connexion fonctionne sans mot de passe.

## Escalader si

Plus aucun accès SSH au serveur : passer par la console de l'hyperviseur ou du cloud.

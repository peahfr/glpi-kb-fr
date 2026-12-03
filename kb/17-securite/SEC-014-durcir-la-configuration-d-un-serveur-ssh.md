---
id: SEC-014
titre: "Durcir la configuration d'un serveur SSH"
categorie: "Sécurité et réponse à incident > Serveurs"
niveau: N2
faq: false
mots_cles: [durcissement SSH, PasswordAuthentication no, PermitRootLogin, AllowGroups, ed25519, sshd_config.d, MFA SSH]
systemes: [OpenSSH, Debian, Ubuntu, RHEL]
references: ["man sshd_config", "sshd -T"]
maj: 2026-12
---

## Symptômes

Audit de sécurité ou mise en service d'un serveur : la configuration SSH par défaut est trop permissive (mot de passe autorisé, connexion root).

## Diagnostic

```bash
sshd -T | grep -Ei "passwordauthentication|permitrootlogin|pubkeyauthentication|allowgroups|maxauthtries|x11forwarding"
```

## Résolution

1. Vérifier d'abord qu'une connexion **par clé** fonctionne pour un compte d'administration (sinon vous vous enfermez dehors).
2. Créer `/etc/ssh/sshd_config.d/10-durcissement.conf` :

```
PermitRootLogin no
PasswordAuthentication no
KbdInteractiveAuthentication no
PubkeyAuthentication yes
AllowGroups ssh-admins
MaxAuthTries 3
LoginGraceTime 30
X11Forwarding no
AllowAgentForwarding no
ClientAliveInterval 300
ClientAliveCountMax 2
```

3. Valider et recharger **en gardant la session actuelle ouverte** : `sshd -t && systemctl reload ssh`, puis tester une nouvelle connexion depuis un autre terminal.
4. Compléter : accès réseau restreint (VPN/bastion), fail2ban (SEC-007), clés ed25519, certificats SSH ou MFA pour les accès sensibles, journalisation centralisée.

## Vérification

Connexion par mot de passe refusée, connexion root refusée, connexion par clé d'un membre de `ssh-admins` acceptée.

## Escalader si

Comptes applicatifs dépendant de l'authentification par mot de passe : plan de migration vers des clés.

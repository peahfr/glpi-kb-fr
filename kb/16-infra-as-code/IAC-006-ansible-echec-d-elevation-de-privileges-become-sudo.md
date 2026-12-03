---
id: IAC-006
titre: "Ansible : échec d'élévation de privilèges (become / sudo)"
categorie: "Infrastructure as Code > Ansible"
niveau: N3
faq: false
mots_cles: [become, sudo, Missing sudo password, become_method, NOPASSWD, ansible become password, privilege escalation]
systemes: [Ansible 2.15+ / ansible-core]
references: ["Documentation Ansible : Understanding privilege escalation"]
maj: 2026-12
---

## Symptômes

`fatal: [srv]: FAILED! => {"msg": "Missing sudo password"}` ou `Timeout (12s) waiting for privilege escalation prompt`.

## Diagnostic

1. Le compte Ansible a-t-il un droit sudo ? `sudo -l -U ansible` sur l'hôte.
2. Le droit sudo exige-t-il un mot de passe ?
3. Le message d'invite sudo est-il personnalisé (le délai d'attente expire car Ansible ne reconnaît pas l'invite) ?

## Résolution

1. Option recommandée pour un compte d'automatisation dédié, avec clé SSH et accès restreint : sudo sans mot de passe, via un fichier validé par `visudo` :

```
# /etc/sudoers.d/ansible  (créé avec visudo -f)
ansible ALL=(ALL) NOPASSWD: ALL
```

   (Restreindre davantage si la politique de sécurité l'exige.)
2. Sinon, fournir le mot de passe sudo : `ansible-playbook site.yml --ask-become-pass`, ou `ansible_become_password` chiffré avec Ansible Vault (IAC-008).
3. Activer l'élévation là où elle est nécessaire : `become: true` au niveau du play ou de la tâche.
4. Invite personnalisée : retirer l'option `passprompt` de sudoers ou ajuster le délai (`timeout` dans `ansible.cfg`).

## Vérification

`ansible srv -b -m command -a whoami` renvoie `root`.

## Escalader si

La politique interdit tout sudo sans mot de passe : utiliser Vault et un coffre pour le mot de passe sudo.

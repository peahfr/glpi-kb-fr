---
id: FW-016
titre: "FortiGate : utilisateurs non reconnus (FSSO, LDAP ou RADIUS)"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N2
faq: false
mots_cles: [FortiGate, FSSO, LDAP, RADIUS, authentification, groupe AD, identité, collector agent]
systemes: [FortiGate, FortiOS 7.x, Active Directory]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

Des règles basées sur les groupes AD ne s'appliquent pas : l'utilisateur tombe sur la règle par défaut, ou l'authentification VPN échoue.

## Diagnostic

```text
diagnose debug authd fsso list
diagnose firewall auth list
diagnose test authserver ldap AD-LDAP jdupont '<mot de passe>'
```

- `fsso list` : l'utilisateur et son IP sont-ils connus du FortiGate ?
- `auth list` : utilisateurs authentifiés et groupes associés.
- `test authserver` : le FortiGate interroge-t-il correctement l'annuaire, et quels groupes remonte-t-il ?

## Causes probables

- Agent collecteur FSSO arrêté ou ne lisant plus les journaux des contrôleurs de domaine.
- Utilisateur ajouté récemment à un groupe : l'information n'est pas encore remontée (nouvelle ouverture de session nécessaire).
- Compte de liaison LDAP expiré ou verrouillé (UTIL-012).
- LDAPS : certificat du contrôleur de domaine expiré ou non approuvé.
- Poste derrière un serveur RDS / Citrix : plusieurs utilisateurs sur la même IP (agent TS nécessaire).

## Résolution

1. Redémarrer le service du collecteur et vérifier sa liste d'utilisateurs connectés.
2. Corriger le compte de liaison ou le certificat LDAPS.
3. Faire fermer puis rouvrir la session de l'utilisateur.

## Vérification

`diagnose firewall auth list` affiche l'utilisateur avec le bon groupe, et le trafic passe par la règle attendue (FW-001).

## Escalader si

Problème général après une mise à jour des contrôleurs de domaine : vérifier les exigences de signature LDAP et l'audit des événements de connexion.

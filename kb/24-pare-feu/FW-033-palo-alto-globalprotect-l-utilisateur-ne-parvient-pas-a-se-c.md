---
id: FW-033
titre: "Palo Alto GlobalProtect : l'utilisateur ne parvient pas à se connecter"
categorie: "Pare-feu > Palo Alto Networks"
niveau: N2
faq: false
mots_cles: [Palo Alto, GlobalProtect, VPN, portail, passerelle, PanGPS, télétravail]
systemes: [Palo Alto PAN-OS 10.x / 11.x, GlobalProtect 6.x]
references: ["https://docs.paloaltonetworks.com"]
maj: 2026-12
---

## Symptômes

GlobalProtect reste sur « Connecting », affiche une erreur d'authentification ou de certificat, ou se connecte sans accès aux ressources.

## Diagnostic

1. *Monitor › Logs › GlobalProtect* (PAN-OS 9.1 et suivants) : étape en échec (portail, passerelle, authentification, attribution d'adresse).
2. CLI : `show global-protect-gateway current-user`.
3. Poste : *Paramètres › Dépannage* dans l'agent GlobalProtect, puis « Collecter les journaux » à joindre au ticket.

## Causes probables

- Certificat du portail ou de la passerelle expiré, ou non approuvé par le poste.
- Échec d'authentification (mot de passe, MFA, groupe non autorisé dans la configuration du portail).
- Pool d'adresses épuisé.
- Agent trop ancien pour la version de PAN-OS.
- Accès réseau du poste filtré (hôtel, portail captif à valider d'abord).

## Résolution

1. Renouveler le certificat et vérifier la chaîne complète.
2. Corriger le compte ou l'appartenance au groupe.
3. Agrandir le pool d'adresses.
4. Mettre à jour l'agent (déploiement depuis le portail ou par l'outil de gestion des postes).

## Vérification

L'utilisateur apparaît dans `show global-protect-gateway current-user` et joint ses ressources internes.

## Escalader si

Connecté mais sans accès : routes du split tunnel, DNS et règles de sécurité de la zone VPN (NET-010).

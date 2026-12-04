---
id: FW-025
titre: "Cisco Secure Client (AnyConnect) : la connexion VPN échoue"
categorie: "Pare-feu > Cisco ASA et FTD"
niveau: N2
faq: false
mots_cles: [Cisco Secure Client, AnyConnect, VPN, DART, vpn-sessiondb, télétravail, login failed]
systemes: [Cisco ASA, Cisco FTD, Cisco Secure Client 5.x]
references: ["https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

L'utilisateur nomade obtient « Login failed », « Connection attempt has failed » ou se connecte puis est déconnecté.

## Diagnostic

1. Sur l'ASA : `show vpn-sessiondb anyconnect filter name jdupont` et, pendant une tentative, `debug webvpn anyconnect 255` (puis `undebug all`).
2. Journaux d'authentification (RADIUS/LDAP, MFA).
3. Sur le poste : outil **DART** fourni avec Cisco Secure Client, qui collecte tous les journaux en un fichier à joindre au ticket.

## Causes probables

- Identifiants, compte expiré ou MFA non validée.
- Utilisateur absent du groupe autorisé par la *group-policy* / le *connection profile*.
- Pool d'adresses épuisé.
- Limite de connexions simultanées (`vpn-simultaneous-logins`) atteinte par une session fantôme.
- Certificat serveur expiré ou non approuvé.
- Version du client trop ancienne par rapport à la tête de réseau.

## Résolution

1. Corriger le compte ou le groupe.
2. Fermer la session fantôme : `vpn-sessiondb logoff name jdupont`.
3. Agrandir le pool ou réduire la durée d'inactivité.
4. Renouveler le certificat, mettre à jour le client.

## Vérification

`show vpn-sessiondb anyconnect` affiche l'utilisateur avec une adresse attribuée, et le poste joint ses ressources.

## Escalader si

Connecté mais aucune ressource : split tunneling, DNS ou ACL du VPN (NET-010).

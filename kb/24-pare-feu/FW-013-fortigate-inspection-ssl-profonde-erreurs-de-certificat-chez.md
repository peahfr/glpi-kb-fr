---
id: FW-013
titre: "FortiGate : inspection SSL profonde, erreurs de certificat chez les utilisateurs"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N2
faq: false
mots_cles: [FortiGate, inspection SSL, deep inspection, certificat, Fortinet_CA_SSL, NET::ERR_CERT_AUTHORITY_INVALID, exemption]
systemes: [FortiGate, FortiOS 7.x, Windows, macOS]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

Les navigateurs affichent « Votre connexion n'est pas privée » (`NET::ERR_CERT_AUTHORITY_INVALID`) sur tous les sites, ou certaines applications (mises à jour, clients lourds, applications bancaires) ne se connectent plus.

## Diagnostic

1. Afficher le certificat du site dans le navigateur : s'il est émis par le FortiGate, l'inspection profonde est active sur ce flux.
2. Vérifier si le poste fait confiance à l'autorité utilisée par le profil SSL (par défaut `Fortinet_CA_SSL`, idéalement remplacée par un certificat de votre PKI interne).
3. Applications qui épinglent leur certificat (*certificate pinning*) : elles refusent toute interception.

## Résolution

1. Déployer le certificat d'autorité du profil dans le magasin « Autorités de certification racines de confiance » de tous les postes (GPO, Intune), et dans les navigateurs ou outils qui ont leur propre magasin (Firefox, Java, Python).
2. Ajouter des **exemptions** dans le profil d'inspection : catégories santé et banque (souvent imposé par la réglementation), domaines des éditeurs dont les clients épinglent leur certificat, mises à jour système.
3. Préférer un certificat d'autorité issu de la PKI interne plutôt que celui fourni par défaut.

## Vérification

Le certificat présenté chaîne vers une autorité de confiance du poste ; les applications exemptées fonctionnent.

## Escalader si

Le déploiement concerne des postes non gérés (BYOD, invités) : ne pas appliquer l'inspection profonde à ces réseaux.

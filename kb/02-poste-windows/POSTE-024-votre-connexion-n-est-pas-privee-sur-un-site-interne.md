---
id: POSTE-024
titre: "« Votre connexion n'est pas privée » sur un site interne"
categorie: "Poste de travail Windows > Navigateurs"
niveau: N2
faq: false
mots_cles: [connexion pas privée, NET::ERR_CERT_DATE_INVALID, certificat, NET::ERR_CERT_COMMON_NAME_INVALID, site interne, HTTPS]
systemes: [Microsoft Edge, Google Chrome, Windows]
references: ["https://support.google.com/chrome/answer/6098869"]
maj: 2026-12
---

## Symptômes

En ouvrant un site interne (intranet, GLPI, interface d'un équipement), le navigateur affiche « Votre connexion n'est pas privée » avec un code `NET::ERR_CERT_...`.

## Diagnostic

Lire le code exact :
- `ERR_CERT_DATE_INVALID` : certificat expiré **ou** horloge du PC fausse ;
- `ERR_CERT_COMMON_NAME_INVALID` : le nom tapé ne correspond pas au certificat (adresse IP au lieu du nom, ancien nom) ;
- `ERR_CERT_AUTHORITY_INVALID` : certificat émis par une autorité inconnue du poste (autorité interne non déployée, certificat auto-signé, inspection SSL : FW-013).

## Résolution

1. Vérifier l'heure du PC (POSTE-014).
2. Utiliser le nom officiel du site (celui du certificat), pas son adresse IP.
3. Certificat expiré : prévenir l'équipe qui gère le serveur (WEB-001, ADS-013) ; ne pas demander aux utilisateurs de « continuer quand même ».
4. Autorité interne inconnue : déployer le certificat de l'autorité par GPO ou Intune sur les postes.

## Vérification

Le site s'ouvre avec le cadenas, sans avertissement.

## Escalader si

L'avertissement apparaît sur un site **externe** connu (banque, Microsoft) : possible interception, à signaler à la sécurité.

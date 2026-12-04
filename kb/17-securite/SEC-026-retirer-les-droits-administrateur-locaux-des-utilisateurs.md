---
id: SEC-026
titre: "Retirer les droits administrateur locaux des utilisateurs"
categorie: "Sécurité et réponse à incident > Postes et EDR"
niveau: N3
faq: false
mots_cles: [administrateur local, droits admin, moindre privilège, LAPS, Intune, Endpoint Privilege Management, GPO]
systemes: [Windows 10, Windows 11, Intune, Active Directory]
references: ["https://learn.microsoft.com/mem/intune/protect/endpoint-security-account-protection-policy", "https://cyber.gouv.fr"]
maj: 2026-12
---

## Symptômes

De nombreux utilisateurs sont administrateurs de leur poste : installations sauvages, désactivation de protections, propagation facilitée d'un logiciel malveillant.

## Diagnostic

1. Recenser les membres du groupe Administrateurs locaux (script d'inventaire, GLPI Agent, rapport Intune).
2. Identifier les besoins réels (logiciels qui demandent l'élévation, développeurs, techniciens).

## Résolution

1. Fournir des alternatives **avant** de retirer les droits : catalogue d'applications (POSTE-019), installation par le support, outil d'élévation contrôlée (Intune Endpoint Privilege Management ou équivalent) pour les cas restants.
2. Gérer le groupe Administrateurs local de façon centralisée : Intune (*Protection du compte › Appartenance au groupe d'utilisateurs local*) ou GPO (groupes restreints / préférences).
3. Mot de passe unique et tournant pour le compte administrateur local intégré : LAPS (ADS-015).
4. Procéder par vagues, en commençant par un service pilote, avec communication aux utilisateurs.

## Vérification

Le rapport ne montre plus que les comptes autorisés dans les groupes Administrateurs locaux, et le volume de tickets d'installation reste maîtrisé.

## Escalader si

Logiciels métier qui exigent les droits administrateur pour fonctionner : demander une version corrigée à l'éditeur ou documenter une exception limitée.

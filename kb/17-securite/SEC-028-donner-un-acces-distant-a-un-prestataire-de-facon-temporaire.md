---
id: SEC-028
titre: "Donner un accès distant à un prestataire de façon temporaire et tracée"
categorie: "Sécurité et réponse à incident > Accès tiers"
niveau: N2
faq: false
mots_cles: [prestataire, accès tiers, télémaintenance, VPN prestataire, bastion, compte temporaire, traçabilité]
systemes: [VPN, bastion, Active Directory, Entra ID]
references: ["https://cyber.gouv.fr"]
maj: 2026-12
---

## Symptômes

Un éditeur ou un prestataire demande un accès à distance à un serveur pour une intervention ou une maintenance.

## Diagnostic

Questions à poser :
1. Quel périmètre exact (serveurs, applications) et quels droits ?
2. Quelle durée (intervention ponctuelle ou contrat de maintenance) ?
3. Quel moyen (outil de prise en main fourni par le prestataire, VPN, bastion) ?
4. Qui valide et qui supervise côté interne ?

## Résolution

1. **Compte nominatif** par intervenant (jamais de compte partagé), avec date d'expiration (UTIL-013) et double authentification.
2. Accès par VPN dédié ou, mieux, par **bastion** qui enregistre les sessions ; règles de pare-feu limitées aux seules cibles.
3. Ne pas installer d'outil de prise en main permanent fourni par le prestataire sur les serveurs ; si un outil est nécessaire, l'activer uniquement pendant l'intervention.
4. Activer le compte au début de l'intervention et le désactiver à la fin.
5. Inscrire l'intervention au ticket (heure de début et de fin, actions réalisées).

## Vérification

À la fin de l'intervention, le compte est désactivé, les journaux d'accès sont conservés et le ticket est complet.

## Escalader si

Le prestataire demande un accès permanent avec droits administrateur : validation par le RSSI et clause contractuelle de sécurité.

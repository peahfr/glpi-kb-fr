---
id: AZ-022
titre: "Microsoft Defender for Cloud : traiter en priorité les bonnes recommandations"
categorie: "Microsoft Azure > Sécurité Azure"
niveau: N3
faq: false
mots_cles: [Defender for Cloud, recommandations, Secure Score, posture de sécurité, CSPM, exposition]
systemes: [Microsoft Defender for Cloud]
references: ["https://learn.microsoft.com/azure/defender-for-cloud/review-security-recommendations"]
maj: 2026-12
---

## Symptômes

Defender for Cloud affiche des centaines de recommandations et un Secure Score faible ; l'équipe ne sait pas par où commencer.

## Diagnostic

1. Trier par **niveau de risque** (et par chemins d'attaque, si le plan CSPM avancé est activé), plutôt que par nombre.
2. Repérer les recommandations qui touchent des ressources **exposées sur Internet** ou contenant des données sensibles.

## Résolution

Priorités habituelles :
1. **Identités** : MFA pour tous les comptes ayant des droits sur l'abonnement, pas de comptes externes ou obsolètes avec des rôles propriétaires.
2. **Exposition réseau** : ports d'administration (RDP, SSH) ouverts sur Internet (AZ-015), comptes de stockage et bases accessibles publiquement (AZ-010).
3. **Vulnérabilités** des VM et des images de conteneurs, correctifs manquants.
4. **Chiffrement et sauvegarde** des données sensibles (AZ-014).
5. Utiliser la correction rapide (*Fix*) quand elle existe, et des stratégies Azure Policy (AZ-020) pour éviter que le problème revienne.
6. Exempter, avec justification et date de revue, ce qui n'est pas applicable.

## Vérification

Le Secure Score progresse et plus aucune recommandation de risque élevé ne concerne une ressource exposée.

## Escalader si

Ressource critique non conforme qui ne peut pas être corrigée rapidement : inscription au registre des risques avec le RSSI.

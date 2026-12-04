---
id: SEC-020
titre: "Alerte « déplacement impossible » sur un compte Microsoft 365"
categorie: "Sécurité et réponse à incident > Identités"
niveau: N2
faq: false
mots_cles: [impossible travel, déplacement impossible, connexion suspecte, Entra ID Protection, Defender for Cloud Apps, VPN]
systemes: [Microsoft Entra ID, Microsoft Defender for Cloud Apps]
references: ["https://learn.microsoft.com/entra/id-protection/concept-identity-protection-risks"]
maj: 2026-12
---

## Symptômes

Une alerte signale qu'un utilisateur s'est connecté depuis deux pays éloignés dans un délai trop court pour un déplacement réel.

## Diagnostic

1. Journaux de connexion de l'utilisateur (ENTRA-017) : adresses IP, pays, appareils, applications, résultat (réussite avec MFA ?).
2. Explications légitimes fréquentes : **VPN** d'entreprise ou personnel, relais de sécurité cloud, téléphone en itinérance, adresse IP mal géolocalisée.
3. Signaux d'alerte : appareil inconnu, navigateur inhabituel, connexion réussie sans MFA, création de règles de boîte aux lettres juste après.

## Résolution

1. Contacter l'utilisateur par un **autre canal** (téléphone) : était-ce lui ? Utilise-t-il un VPN ?
2. Légitime : classer l'alerte, et déclarer les adresses du VPN d'entreprise comme **emplacements nommés** de confiance pour réduire ces faux positifs.
3. Non reconnu : révoquer les sessions, réinitialiser le mot de passe, vérifier les méthodes MFA et les règles de boîte (SEC-002).

## Vérification

Le risque de l'utilisateur est revenu à « aucun » et aucune activité anormale ne suit.

## Escalader si

Connexion réussie confirmée depuis un pays inconnu : incident de sécurité, suivre SEC-002 et préserver les journaux (SEC-010).

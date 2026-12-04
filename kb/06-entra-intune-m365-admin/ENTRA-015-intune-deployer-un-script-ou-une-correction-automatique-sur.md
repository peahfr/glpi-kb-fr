---
id: ENTRA-015
titre: "Intune : déployer un script ou une correction automatique sur les postes"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Intune"
niveau: N3
faq: false
mots_cles: [Intune, script PowerShell, remédiation, scripts de plateforme, correction automatique, détection]
systemes: [Microsoft Intune, Windows 10, Windows 11]
references: ["https://learn.microsoft.com/mem/intune/fundamentals/remediations"]
maj: 2026-12
---

## Symptômes

Un réglage doit être appliqué ou corrigé sur tout le parc (clé de registre, service, nettoyage) et aucun paramètre Intune natif ne le couvre.

## Diagnostic

Deux mécanismes dans *Appareils › Scripts et corrections* :
- **Scripts de plateforme** : exécutés une fois (relancés seulement s'ils changent).
- **Corrections (Remediations)** : un script de **détection** et un script de **correction**, exécutés selon une planification ; nécessitent une licence Windows Entreprise E3/E5 (ou équivalent éducation / Windows 365) pour les utilisateurs.

## Résolution

1. Écrire un script de détection qui renvoie le code de sortie `1` si le problème est présent, `0` sinon.
2. Écrire le script de correction ; le tester localement en contexte système.
3. Créer la correction, choisir le contexte (système ou utilisateur), l'architecture 64 bits, la planification (quotidienne, horaire).
4. Affecter d'abord à un groupe pilote, puis élargir.
5. Ne jamais mettre de mot de passe en clair dans un script.

## Vérification

Le rapport de la correction montre les postes « Problème résolu » et le nombre de postes en échec diminue.

## Escalader si

Le script touche des réglages de sécurité : validation par la sécurité avant déploiement général.

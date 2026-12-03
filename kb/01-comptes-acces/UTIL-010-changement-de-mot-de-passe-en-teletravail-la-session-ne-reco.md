---
id: UTIL-010
titre: "Changement de mot de passe en télétravail : la session ne reconnaît pas le nouveau mot de passe"
categorie: "Comptes et accès > Active Directory"
niveau: N1
faq: false
mots_cles: [télétravail, identifiants en cache, mot de passe désynchronisé, VPN, nouveau mot de passe, ancien mot de passe]
systemes: [Windows 10/11, Active Directory]
references: ["Identifiants mis en cache (cached logon)"]
maj: 2026-12
---

## Symptômes

L'utilisateur a changé (ou fait réinitialiser) son mot de passe depuis chez lui. Windows n'accepte que l'ancien mot de passe à l'ouverture de session, alors que Microsoft 365 et le VPN demandent le nouveau. Des messages « Windows a besoin de vos informations d'identification actuelles » apparaissent.

## Diagnostic

1. Le poste est hors du réseau de l'entreprise : Windows ouvre la session avec les **identifiants mis en cache** lors de la dernière connexion au domaine.
2. Vérifier si le VPN peut être établi **avant** l'ouverture de session (selon la solution VPN) ou seulement après.

## Résolution

1. Ouvrir la session Windows avec l'**ancien** mot de passe (toujours en cache).
2. Connecter le VPN avec le **nouveau** mot de passe.
3. Une fois le VPN établi, verrouiller la session (`Win + L`) et la déverrouiller avec le **nouveau** mot de passe : Windows contacte un contrôleur de domaine et met à jour le cache.
4. Si l'option existe : redémarrer et utiliser la connexion VPN « avant ouverture de session » (Always On VPN, pré-logon).
5. Mettre à jour le mot de passe sur le téléphone pour éviter le verrouillage.

## Vérification

Après redémarrage, la session s'ouvre avec le nouveau mot de passe, sans message d'identifiants à mettre à jour.

## Escalader si

Le VPN refuse le nouveau mot de passe : vérifier la synchronisation (attendre 30 min) ou escalader en N2 (NET-010).

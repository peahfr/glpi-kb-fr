---
id: UTIL-007
titre: "Départ d'un collaborateur : désactivation des accès"
categorie: "Comptes et accès > Cycle de vie des comptes"
niveau: N1
faq: false
mots_cles: [départ, offboarding, désactivation compte, boîte partagée, révocation, Disable-ADAccount]
systemes: [Active Directory, Microsoft 365]
references: ["Get-Help Disable-ADAccount"]
maj: 2026-12
---

## Symptômes

Ticket RH : un collaborateur quitte l'entreprise à une date donnée.

## Diagnostic

1. Confirmer la date et l'heure de départ avec les RH (départ conflictuel = désactivation immédiate, en coordination).
2. Demander au manager : que faire de la messagerie (transfert, boîte partagée) et des fichiers OneDrive (transfert à qui).

## Résolution

1. **Désactiver** (ne pas supprimer) le compte et le déplacer dans l'OU des comptes désactivés :

```powershell
Disable-ADAccount jdupont
Set-ADUser jdupont -Description "Désactivé le $(Get-Date -f yyyy-MM-dd) - ticket #1234"
Get-ADUser jdupont | Move-ADObject -TargetPath "OU=Desactives,DC=entreprise,DC=local"
```

2. **Révoquer les sessions Microsoft 365** (Entra > utilisateur > **Révoquer les sessions**) : désactiver l'AD ne coupe pas immédiatement les jetons déjà émis.
3. **Messagerie** : convertir en boîte partagée et donner l'accès au manager (ENTRA-009), puis retirer la licence.
4. **OneDrive** : donner l'accès au manager avant expiration du délai de rétention.
5. Retirer les groupes sensibles, désactiver les accès VPN, applications métier, badge, téléphone.
6. Récupérer le matériel et noter son retour dans GLPI.
7. Planifier la suppression définitive selon la politique de rétention (ex. 90 jours).

## Vérification

Une tentative de connexion avec le compte échoue ; le manager accède à la boîte partagée.

## Escalader si

Suspicion d'exfiltration de données avant le départ : prévenir le responsable sécurité avant toute autre action (préservation des preuves).

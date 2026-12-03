---
id: UTIL-008
titre: "Accès refusé à un dossier partagé"
categorie: "Comptes et accès > Partages et droits"
niveau: N1
faq: false
mots_cles: [accès refusé, dossier partagé, droits NTFS, "Vous n'avez pas l'autorisation", partage réseau, groupe]
systemes: [Windows Server, Windows 10/11]
references: ["Get-Help Get-Acl", "whoami /groups"]
maj: 2026-12
---

## Symptômes

« Vous n'avez actuellement pas l'autorisation d'accéder à ce dossier » ou « \\\\serveur\\partage n'est pas accessible. Accès refusé ».

## Diagnostic

1. Vérifier que la demande d'accès est validée par le responsable du dossier (le N1 ne donne pas de droits sans validation).
2. Vérifier les groupes de l'utilisateur : sur son poste, `whoami /groups`, ou côté AD : `Get-ADPrincipalGroupMembership jdupont | Select Name`.
3. Identifier le groupe qui donne accès au dossier (onglet **Sécurité** du dossier, ou `Get-Acl \\srv\partage\dossier | Format-List`).

## Causes probables

- L'utilisateur n'est pas dans le bon groupe.
- Il vient d'être ajouté au groupe mais son jeton de session est ancien.
- Les droits NTFS et les droits de partage ne sont pas cohérents.

## Résolution

1. Ajouter l'utilisateur au groupe approprié (jamais de droit nominatif directement sur le dossier) :

```powershell
Add-ADGroupMember -Identity "GG_Compta_Lecture" -Members jdupont
```

2. Demander à l'utilisateur de **fermer puis rouvrir sa session** (ou de verrouiller/déverrouiller avec un poste connecté au réseau) pour obtenir un nouveau jeton avec ses groupes.
3. Si le dossier est un lecteur mappé, le déconnecter et le reconnecter (UTIL-009).

## Vérification

L'utilisateur ouvre le dossier et peut effectuer l'action demandée (lecture ou modification).

## Escalader si

Le groupe est correct et la session a été rouverte mais l'accès reste refusé : escalader en N2 pour analyser les droits effectifs (onglet **Sécurité** > **Avancé** > **Accès effectif**).

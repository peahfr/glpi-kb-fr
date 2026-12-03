---
id: UTIL-012
titre: "Compte de service : mot de passe expiré, applications en panne"
categorie: "Comptes et accès > Comptes de service"
niveau: N2
faq: false
mots_cles: [compte de service, mot de passe expiré, gMSA, service ne démarre pas, erreur 1069, tâche planifiée]
systemes: [Windows Server 2016+]
references: ["Get-Help New-ADServiceAccount", "Erreur 1069 : échec d'ouverture de session du service"]
maj: 2026-12
---

## Symptômes

Un service Windows ne démarre plus (« Erreur 1069 : le service n'a pas démarré en raison d'un échec d'ouverture de session »), des tâches planifiées échouent, une application métier perd l'accès à sa base de données.

## Diagnostic

1. Identifier le compte utilisé par le service : `services.msc` > propriétés > **Connexion**, ou :

```powershell
Get-CimInstance Win32_Service | Where-Object StartName -like "*svc_*" | Select Name, StartName, State
```

2. Vérifier l'état du compte : `Get-ADUser svc_appli -Properties PasswordExpired, PasswordLastSet, LockedOut, PasswordNeverExpires`.

## Causes probables

- Mot de passe expiré (le compte n'était pas exclu de l'expiration).
- Mot de passe changé dans l'AD sans mise à jour sur tous les serveurs qui l'utilisent.

## Résolution

1. **Correction immédiate** : réinitialiser le mot de passe, puis le mettre à jour partout où le compte est utilisé (services, tâches planifiées, pools IIS, chaînes de connexion). Redémarrer les services.
2. **Correction durable** : migrer vers un **compte de service géré de groupe (gMSA)**, dont le mot de passe est changé automatiquement :

```powershell
# Une fois par forêt, si absent :
Add-KdsRootKey -EffectiveTime ((Get-Date).AddHours(-10))
New-ADServiceAccount -Name gmsa_appli -DNSHostName gmsa_appli.entreprise.local `
  -PrincipalsAllowedToRetrieveManagedPassword "GG_Serveurs_Appli"
# Sur le serveur membre :
Install-ADServiceAccount gmsa_appli ; Test-ADServiceAccount gmsa_appli
```

   Dans le service, saisir `DOMAINE\gmsa_appli$` avec un mot de passe vide.
3. Documenter chaque compte de service (où il est utilisé) dans GLPI.

## Vérification

Les services démarrent, les tâches planifiées s'exécutent et l'application fonctionne.

## Escalader si

L'application ne prend pas en charge les gMSA : prévoir une rotation documentée et une alerte d'expiration.

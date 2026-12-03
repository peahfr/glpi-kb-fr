---
id: UTIL-004
titre: "Erreur « La relation d'approbation entre cette station de travail et le domaine principal a échoué »"
categorie: "Comptes et accès > Active Directory"
niveau: N2
faq: false
mots_cles: [relation d'approbation, trust relationship, canal sécurisé, Test-ComputerSecureChannel, mot de passe ordinateur]
systemes: [Windows 10/11, Windows Server 2016+]
references: ["Get-Help Test-ComputerSecureChannel", "Get-Help Reset-ComputerMachinePassword"]
maj: 2026-12
---

## Symptômes

À l'ouverture de session : « La relation d'approbation entre cette station de travail et le domaine principal a échoué ». Les comptes du domaine ne peuvent plus se connecter, seuls les comptes locaux fonctionnent.

## Diagnostic

1. Se connecter avec un compte administrateur local (ou débrancher le câble réseau pour utiliser des identifiants en cache).
2. Tester le canal sécurisé :

```powershell
Test-ComputerSecureChannel -Verbose
```

3. Vérifier dans l'AD que le compte ordinateur existe et n'est pas désactivé.

## Causes probables

- Poste restauré depuis une ancienne image ou un instantané de VM.
- Poste resté éteint très longtemps, ou compte ordinateur réinitialisé/supprimé dans l'AD.
- Deux postes portant le même nom.

## Résolution

1. Réparer sans quitter le domaine (session admin locale, réseau d'entreprise joignable) :

```powershell
Test-ComputerSecureChannel -Repair -Credential (Get-Credential DOMAINE\admin.n2)
# ou
Reset-ComputerMachinePassword -Server DC01 -Credential (Get-Credential DOMAINE\admin.n2)
```

2. Redémarrer le poste.
3. Si le compte ordinateur a été supprimé : retirer le poste du domaine (groupe de travail), redémarrer, puis le rejoindre à nouveau (`Add-Computer -DomainName domaine.local -Restart`).

## Vérification

`Test-ComputerSecureChannel` renvoie `True` et l'utilisateur ouvre sa session de domaine.

## Escalader si

Le problème touche de nombreux postes en même temps : vérifier la réplication AD (ADS-001) et l'heure des contrôleurs de domaine (ADS-007).

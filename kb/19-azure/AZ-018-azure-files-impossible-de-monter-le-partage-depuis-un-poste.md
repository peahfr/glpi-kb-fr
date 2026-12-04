---
id: AZ-018
titre: "Azure Files : impossible de monter le partage depuis un poste (port 445)"
categorie: "Microsoft Azure > Stockage Azure"
niveau: N2
faq: false
mots_cles: [Azure Files, SMB, port 445, partage de fichiers Azure, point de terminaison privé, Entra Kerberos]
systemes: [Azure Files, Windows 11, Windows Server]
references: ["https://learn.microsoft.com/troubleshoot/azure/azure-storage/files/connectivity/files-troubleshoot-smb-connectivity"]
maj: 2026-12
---

## Symptômes

Le montage d'un partage `\\<compte>.file.core.windows.net\<partage>` échoue (erreur 53 ou 67, « chemin réseau introuvable »).

## Diagnostic

```powershell
Test-NetConnection <compte>.file.core.windows.net -Port 445
Resolve-DnsName <compte>.file.core.windows.net
```

- Port 445 bloqué : très fréquent depuis Internet (fournisseurs d'accès, réseaux d'entreprise qui bloquent le SMB sortant).
- Le nom se résout en adresse publique alors qu'un **point de terminaison privé** existe : problème DNS (AZ-010).
- Réseau du compte de stockage restreint (pare-feu du compte) : l'adresse du client n'est pas autorisée.

## Résolution

1. Accès depuis le site : passer par le VPN site à site ou ExpressRoute avec un point de terminaison privé, et une résolution DNS interne vers l'adresse privée.
2. Postes nomades : VPN point à site, ou synchronisation via Azure File Sync sur un serveur local.
3. Authentification : pour des comptes hybrides, configurer l'authentification Kerberos (AD DS ou Entra Kerberos) plutôt que la clé du compte de stockage, puis attribuer les rôles RBAC de partage.
4. Ne pas ouvrir le SMB sur Internet.

## Vérification

`Test-NetConnection` sur 445 réussit et le partage se monte avec l'identité de l'utilisateur.

## Escalader si

Le SMB sortant est bloqué par la politique de sécurité de l'entreprise : solution d'accès à choisir avec l'équipe réseau.

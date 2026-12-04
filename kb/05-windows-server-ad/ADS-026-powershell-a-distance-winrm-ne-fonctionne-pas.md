---
id: ADS-026
titre: "PowerShell à distance (WinRM) ne fonctionne pas"
categorie: "Windows Server et Active Directory > Administration à distance"
niveau: N2
faq: false
mots_cles: [WinRM, PowerShell remoting, Enter-PSSession, Test-WSMan, 5985, 5986, TrustedHosts, Windows Admin Center]
systemes: [Windows Server, Windows 11, PowerShell]
references: ["https://learn.microsoft.com/powershell/scripting/learn/remoting/winrmsecurity"]
maj: 2026-12
---

## Symptômes

`Enter-PSSession srv-app01` ou Windows Admin Center échoue avec « WinRM cannot complete the operation » ou « Access is denied ».

## Diagnostic

```powershell
Test-WSMan srv-app01
Test-NetConnection srv-app01 -Port 5985
```

- Pas de réponse : service WinRM arrêté ou port 5985 (HTTP) / 5986 (HTTPS) filtré.
- « Access is denied » : le compte n'est pas administrateur du serveur (ou membre de *Utilisateurs de gestion à distance*).
- Serveur hors domaine ou adressé par son IP : Kerberos impossible, il faut HTTPS ou `TrustedHosts`.

## Résolution

1. Sur le serveur : `Enable-PSRemoting -Force` (ou GPO *Autoriser la gestion à distance via WinRM* + règle de pare-feu).
2. Ouvrir 5985/5986 depuis le réseau d'administration uniquement.
3. Utiliser le **nom** du serveur (Kerberos), pas son IP.
4. Hors domaine : préférer un écouteur HTTPS avec certificat ; `TrustedHosts` seulement en dépannage ponctuel.
5. Double saut (accès à un partage depuis la session distante) : utiliser la délégation contrainte basée sur les ressources plutôt que CredSSP.

## Vérification

`Invoke-Command -ComputerName srv-app01 { hostname }` renvoie le nom du serveur.

## Escalader si

WinRM ouvert largement sur tout le réseau : à restreindre (vecteur de mouvement latéral).

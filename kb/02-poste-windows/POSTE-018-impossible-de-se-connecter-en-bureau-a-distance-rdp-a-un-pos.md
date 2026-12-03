---
id: POSTE-018
titre: "Impossible de se connecter en Bureau à distance (RDP) à un poste ou un serveur"
categorie: "Poste de travail Windows > Accès distant"
niveau: N2
faq: false
mots_cles: [bureau à distance, RDP, mstsc, 3389, "Le Bureau à distance ne peut pas se connecter", NLA, Remote Desktop Users]
systemes: [Windows 10/11 Pro/Entreprise, Windows Server]
references: ["Test-NetConnection -Port 3389", "qwinsta"]
maj: 2026-12
---

## Symptômes

« Le Bureau à distance ne peut pas se connecter à l'ordinateur distant », « La connexion a été refusée car le compte d'utilisateur n'est pas autorisé », ou erreur de certificat/CredSSP.

## Diagnostic

1. Joignabilité réseau : `Test-NetConnection pc-cible -Port 3389`.
2. La machine est-elle allumée et non en veille ? (Windows Famille ne peut pas recevoir de connexion RDP.)
3. Le compte fait-il partie des **Administrateurs** ou du groupe **Utilisateurs du Bureau à distance** de la cible ?
4. Sur un serveur : sessions saturées ? `qwinsta /server:SRV01`.

## Causes probables

- RDP désactivé ou port bloqué par le pare-feu Windows.
- Droits manquants sur la machine cible.
- Erreur d'oracle CredSSP / NLA (correctifs de sécurité non alignés entre client et cible).
- Deux sessions administratives déjà ouvertes sur un serveur sans rôle RDS.

## Résolution

1. Activer RDP et ouvrir le pare-feu sur la cible (à distance via PowerShell si WinRM est actif) :

```powershell
Set-ItemProperty 'HKLM:\System\CurrentControlSet\Control\Terminal Server' -Name fDenyTSConnections -Value 0
Enable-NetFirewallRule -DisplayGroup "Bureau à distance"   # "Remote Desktop" en anglais
Add-LocalGroupMember -Group "Utilisateurs du Bureau à distance" -Member "DOMAINE\jdupont"
```

2. Fermer une session déconnectée : `logoff <ID> /server:SRV01`.
3. Erreur CredSSP : mettre à jour la machine la plus ancienne (ne pas affaiblir la stratégie « Correction de l'oracle de chiffrement » durablement).

## Vérification

`mstsc /v:pc-cible` ouvre la session.

## Escalader si

Le port 3389 est filtré entre deux réseaux : demande d'ouverture de flux au N2/N3 réseau (NET-013). Ne jamais exposer RDP directement sur Internet.

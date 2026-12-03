---
id: UTIL-002
titre: "Un compte se verrouille en boucle : trouver la source"
categorie: "Comptes et accès > Active Directory"
niveau: N2
faq: false
mots_cles: [verrouillage répété, événement 4740, 4771, source verrouillage, mot de passe en cache, lockout]
systemes: [Windows Server 2016+]
references: ["Événement de sécurité 4740 (contrôleur de domaine PDC)", "Get-Help Get-WinEvent"]
maj: 2026-12
---

## Symptômes

Le compte est déverrouillé mais se verrouille à nouveau quelques minutes plus tard, souvent après un changement de mot de passe.

## Diagnostic

1. Identifier le contrôleur de domaine émulateur PDC (il centralise les verrouillages) :

```powershell
(Get-ADDomain).PDCEmulator
```

2. Rechercher l'événement **4740** (compte verrouillé) sur ce DC ; le champ *Nom de l'ordinateur appelant* donne la machine source :

```powershell
Get-WinEvent -ComputerName DC01 -FilterHashtable @{LogName='Security'; Id=4740} -MaxEvents 50 |
  Where-Object { $_.Properties[0].Value -eq 'jdupont' } |
  Select TimeCreated, @{n='Source';e={$_.Properties[1].Value}}
```

3. Si la source est un serveur Exchange, un NPS (Wi-Fi) ou un serveur VPN, chercher les événements **4771** / **4625** et les journaux de ce service pour remonter jusqu'au client.

## Causes probables

- Ancien mot de passe enregistré dans le **Gestionnaire d'identification** Windows.
- Smartphone avec la messagerie ou le Wi-Fi d'entreprise configurés avec l'ancien mot de passe.
- Lecteur réseau mappé avec des identifiants explicites, tâche planifiée ou service lancé sous le compte de l'utilisateur.
- Session RDP restée ouverte sur un autre serveur.

## Résolution

1. Sur la machine source : Panneau de configuration > **Gestionnaire d'identification** > supprimer les entrées liées au domaine. En ligne de commande : `cmdkey /list` puis `cmdkey /delete:<cible>`.
2. Sur le téléphone : supprimer puis recréer le compte de messagerie et oublier le réseau Wi-Fi d'entreprise.
3. Fermer les sessions RDP orphelines (`quser /server:SRV01`, puis `logoff <ID> /server:SRV01`).
4. Déverrouiller le compte (UTIL-001).

## Vérification

Aucun nouvel événement 4740 pour ce compte pendant au moins une heure.

## Escalader si

La source est une adresse externe ou inconnue (tentatives de force brute) : traiter comme un incident de sécurité (SEC-002).

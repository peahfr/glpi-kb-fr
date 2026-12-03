---
id: POSTE-006
titre: "Pas d'accès Internet sur un poste filaire"
categorie: "Poste de travail Windows > Réseau"
niveau: N1
faq: false
mots_cles: [pas d'internet, aucun accès internet, câble réseau, ipconfig, 169.254, DNS, réseau non identifié]
systemes: [Windows 10/11]
references: ["ipconfig /all", "Test-NetConnection"]
maj: 2026-12
---

## Symptômes

« Aucun accès Internet » ou « Réseau non identifié » dans la barre des tâches ; les sites ne s'affichent pas.

## Diagnostic

1. Les collègues ont-ils le même problème ? Si oui, incident général : escalader immédiatement.
2. Vérifier le câble et les voyants de la prise réseau (et de la station d'accueil).
3. `ipconfig /all` :
   - adresse en **169.254.x.x** → le poste n'obtient pas d'adresse DHCP ;
   - adresse correcte → tester la passerelle puis le DNS.
4. Tests rapides :

```powershell
ping <passerelle>
Test-NetConnection 8.8.8.8 -Port 53
Resolve-DnsName www.microsoft.com
```

## Causes probables

- Câble débranché ou défectueux, port de station d'accueil mal enfiché.
- Pas de bail DHCP (port switch désactivé, mauvais VLAN).
- Problème DNS seul (les ping vers une IP fonctionnent, pas les noms).

## Résolution

1. Rebrancher le câble, essayer une autre prise murale et un autre câble.
2. Renouveler la configuration :

```cmd
ipconfig /release
ipconfig /renew
ipconfig /flushdns
```

3. Désactiver/réactiver la carte réseau (**Paramètres** > **Réseau et Internet** > **Paramètres réseau avancés**).
4. En dernier recours : **Paramètres** > **Réseau et Internet** > **Paramètres réseau avancés** > **Réinitialisation du réseau** (redémarrage nécessaire, le VPN client peut devoir être réinstallé).

## Vérification

`ipconfig` affiche une adresse du bon réseau et une page web s'ouvre.

## Escalader si

Toujours en 169.254 sur une prise testée avec un autre câble, ou plusieurs postes touchés : escalader en N2 réseau (NET-002, NET-005).

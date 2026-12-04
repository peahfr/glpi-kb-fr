---
id: IMP-015
titre: "Lecteur de carte à puce ou de badge non reconnu sur le PC"
categorie: "Impression et périphériques > Périphériques"
niveau: N2
faq: false
mots_cles: [carte à puce, lecteur de carte, smart card, badge, certificat, CPS, carte agent]
systemes: [Windows 10, Windows 11]
references: ["https://learn.microsoft.com/windows/security/identity-protection/smart-cards/"]
maj: 2026-12
---

## Symptômes

L'application qui utilise la carte (signature, carte professionnelle, authentification forte) indique « Aucune carte détectée » ou « Lecteur absent ».

## Diagnostic

1. Gestionnaire de périphériques : le lecteur apparaît-il sous *Lecteurs de cartes à puce* ? Avec un point d'exclamation ?
2. Le service **Carte à puce** (`SCardSvr`) est-il démarré ? (`Get-Service SCardSvr`)
3. La carte est-elle reconnue : `certutil -scinfo` affiche-t-il ses certificats ?
4. Le middleware de la carte (logiciel de l'émetteur) est-il installé et à jour ?

## Résolution

1. Changer de port USB (éviter les concentrateurs), essayer un autre lecteur.
2. Démarrer le service et le passer en démarrage automatique.
3. Réinstaller le pilote du lecteur et le middleware de la carte.
4. Vérifier que la carte n'est pas expirée ou bloquée (code PIN saisi trop de fois).

## Vérification

`certutil -scinfo` affiche les certificats et l'application reconnaît la carte.

## Escalader si

Carte bloquée ou expirée : renouvellement auprès de l'organisme émetteur.

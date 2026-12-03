---
id: POSTE-010
titre: "Récupérer une clé de récupération BitLocker"
categorie: "Poste de travail Windows > Chiffrement"
niveau: N1
faq: false
mots_cles: [BitLocker, clé de récupération, écran bleu BitLocker, recovery key, 48 chiffres, Entra ID]
systemes: [Windows 10/11, Active Directory, Microsoft Entra ID]
references: ["manage-bde -protectors -get C:"]
maj: 2026-12
---

## Symptômes

Au démarrage, écran « Récupération BitLocker : entrez la clé de récupération pour ce lecteur », avec un **ID de clé** (8 premiers caractères affichés).

## Diagnostic

1. **Vérifier l'identité** de l'appelant : la clé donne accès à tout le contenu du disque.
2. Noter l'**ID de la clé** affiché à l'écran et le nom du PC.
3. Demander ce qui s'est passé : mise à jour du BIOS, changement de station d'accueil, PC démarré sur une clé USB…

## Résolution

1. Retrouver la clé selon l'endroit où elle est sauvegardée :
   - **Microsoft Entra ID / Intune** : centre d'administration Entra > **Appareils** > le PC > **Clés BitLocker** (ou Intune > Appareils > le PC > Clés de récupération).
   - **Active Directory** : console « Utilisateurs et ordinateurs AD » > propriétés de l'ordinateur > onglet **Récupération BitLocker** (fonction installée sur le serveur).
   - L'utilisateur peut aussi la voir lui-même depuis https://myaccount.microsoft.com > **Appareils**, si le PC est inscrit dans Entra.
2. Vérifier que l'ID de clé correspond, puis dicter les 48 chiffres par groupes de 6.
3. Une fois Windows démarré, si le problème venait d'une mise à jour BIOS, suspendre puis reprendre la protection (`manage-bde -protectors -disable C:` avant intervention, `-enable` après).

## Vérification

Windows démarre normalement, et redémarre sans redemander la clé.

## Escalader si

Aucune clé n'est trouvée : les données ne sont pas récupérables sans elle. Escalader en N2 pour vérifier les autres emplacements de sauvegarde avant toute réinstallation.

---
id: POSTE-013
titre: "Windows ne démarre plus : réparation automatique en boucle"
categorie: "Poste de travail Windows > Démarrage"
niveau: N2
faq: false
mots_cles: [réparation automatique, boucle de démarrage, WinRE, bootrec, Préparation de la réparation automatique, INACCESSIBLE_BOOT_DEVICE]
systemes: [Windows 10/11]
references: ["bcdboot", "bootrec"]
maj: 2026-12
---

## Symptômes

« Préparation de la réparation automatique » puis « Votre PC n'a pas démarré correctement », en boucle ; ou écran noir après le logo constructeur.

## Diagnostic

1. Débrancher tous les périphériques USB et la station d'accueil, puis redémarrer.
2. Le disque est-il reconnu dans le BIOS/UEFI ?
3. Le PC est-il chiffré par BitLocker ? Préparer la clé (POSTE-010), elle sera demandée dans WinRE.

## Résolution

1. Dans l'écran bleu WinRE : **Options avancées** > **Dépannage** > **Options avancées** :
   - **Désinstaller des mises à jour** (dernière mise à jour qualité) si le problème suit une mise à jour ;
   - **Restauration du système** si des points existent.
2. **Invite de commandes** depuis WinRE :

```cmd
chkdsk C: /f
sfc /scannow /offbootdir=C:\ /offwindir=C:\Windows
bcdboot C:\Windows
```

   (La lettre de la partition Windows peut être différente dans WinRE : vérifier avec `diskpart` > `list volume`.)
3. Démarrer en **mode sans échec** (Paramètres > Paramètres de démarrage > 4) pour supprimer un pilote ou logiciel récent.
4. Si rien ne fonctionne : sauvegarder les données (démarrage sur clé USB) puis réinstaller.

## Vérification

Windows démarre normalement deux fois de suite.

## Escalader si

Disque non détecté ou erreurs `chkdsk` irréparables : panne matérielle, récupération de données éventuelle.

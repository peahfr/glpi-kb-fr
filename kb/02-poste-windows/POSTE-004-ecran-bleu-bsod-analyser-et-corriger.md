---
id: POSTE-004
titre: "Écran bleu (BSOD) : analyser et corriger"
categorie: "Poste de travail Windows > Stabilité"
niveau: N2
faq: false
mots_cles: [écran bleu, BSOD, minidump, code d'arrêt, IRQL_NOT_LESS_OR_EQUAL, CRITICAL_PROCESS_DIED, pilote]
systemes: [Windows 10/11]
references: ["WinDbg : !analyze -v", "Observateur d'événements > Système > BugCheck (1001)"]
maj: 2026-12
---

## Symptômes

Le PC redémarre brutalement en affichant un écran bleu avec un **code d'arrêt** (ex. `DRIVER_IRQL_NOT_LESS_OR_EQUAL`, `PAGE_FAULT_IN_NONPAGED_AREA`, `CRITICAL_PROCESS_DIED`) et parfois le nom d'un fichier `.sys`.

## Diagnostic

1. Noter le code d'arrêt et le fichier mentionné (photo par l'utilisateur).
2. **Observateur d'événements** > Journaux Windows > **Système** : événement **1001** (BugCheck) et **41** (Kernel-Power).
3. Récupérer les fichiers `C:\Windows\Minidump\*.dmp` et les analyser avec **WinDbg** (`!analyze -v`) : la ligne *MODULE_NAME* / *IMAGE_NAME* désigne le pilote fautif.
4. Le problème est-il apparu après une mise à jour, un nouveau périphérique, une station d'accueil ?

## Causes probables

- Pilote défectueux (carte graphique, réseau, station d'accueil, antivirus/EDR).
- Mémoire vive défaillante.
- Disque en fin de vie, fichiers système corrompus.

## Résolution

1. Mettre à jour le pilote incriminé depuis le site du constructeur (ou revenir à la version précédente : Gestionnaire de périphériques > **Restaurer le pilote**).
2. Mettre à jour le BIOS/UEFI et le firmware de la station d'accueil.
3. Tester la mémoire : `mdsched.exe` (Diagnostic de mémoire Windows) ou l'outil de diagnostic constructeur.
4. Réparer le système (POSTE-011).
5. Si l'écran bleu survient au démarrage : démarrer en **mode sans échec** (WinRE > Dépannage > Options avancées > Paramètres) pour désinstaller le pilote.

## Vérification

Aucun nouvel événement 1001 pendant plusieurs jours d'utilisation normale.

## Escalader si

Erreurs mémoire ou disque détectées : intervention matérielle (garantie constructeur).

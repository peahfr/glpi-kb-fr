---
id: ENTRA-014
titre: "Intune : une application ne s'installe pas sur les postes"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Intune"
niveau: N2
faq: false
mots_cles: [Intune, application, Win32, échec installation, IntuneManagementExtension.log, règle de détection, Portail d'entreprise]
systemes: [Microsoft Intune, Windows 10, Windows 11]
references: ["https://learn.microsoft.com/mem/intune/apps/troubleshoot-app-install"]
maj: 2026-12
---

## Symptômes

Une application assignée n'apparaît pas sur les postes, reste « En attente », ou passe en « Échec » dans la console Intune.

## Diagnostic

1. Console Intune › *Applications* › l'application › *État de l'installation de l'appareil* : code d'erreur par poste.
2. Sur le poste : journaux de l'agent `C:\ProgramData\Microsoft\IntuneManagementExtension\Logs\` (`IntuneManagementExtension.log`, `AppWorkload.log`).
3. Vérifier l'**affectation** (groupe d'utilisateurs ou d'appareils, mode *Requis* ou *Disponible*) et les filtres.

## Causes probables

- **Règle de détection** incorrecte : l'application s'installe mais Intune croit qu'elle a échoué (et la réinstalle en boucle).
- Commande d'installation silencieuse erronée ou dépendance manquante.
- Contexte d'installation (système / utilisateur) inadapté.
- Poste qui ne s'est pas synchronisé (hors ligne, agent arrêté).

## Résolution

1. Tester la commande d'installation en contexte système sur un poste de test (`psexec -s` ou session administrateur).
2. Corriger la règle de détection (chemin, clé de registre, version).
3. Forcer la synchronisation : Portail d'entreprise › *Paramètres* › *Synchroniser*, ou *Paramètres › Comptes › Accès Professionnel ou Scolaire › Infos › Synchroniser*.
4. Redémarrer le service *Microsoft Intune Management Extension* si nécessaire.

## Vérification

L'état passe à « Installé » et l'application fonctionne sur le poste.

## Escalader si

Erreurs généralisées sur une application qui fonctionnait : vérifier la dernière modification du paquet ou de l'affectation.

---
id: POSTE-019
titre: "Installer un logiciel sans droits administrateur (Portail d'entreprise, catalogue)"
categorie: "Poste de travail Windows > Logiciels"
niveau: N1
faq: true
mots_cles: [installer logiciel, droits administrateur, Portail d'entreprise, Company Portal, catalogue, UAC]
systemes: [Windows 10, Windows 11, Intune, Configuration Manager]
references: ["https://learn.microsoft.com/mem/intune/user-help/"]
maj: 2026-12
---

## Symptômes

L'utilisateur veut installer un logiciel et Windows demande un compte administrateur (fenêtre de contrôle de compte d'utilisateur).

## Diagnostic

Les utilisateurs n'ont volontairement pas les droits administrateur (sécurité, SEC-026). Les logiciels autorisés sont proposés dans un **catalogue** :
- application **Portail d'entreprise** (Intune) ;
- **Centre logiciel** (Configuration Manager) ;
- ou un formulaire de demande dans l'outil de ticketing.

## Résolution

1. Ouvrir le menu Démarrer, taper « Portail d'entreprise » (ou « Centre logiciel »), rechercher le logiciel et cliquer sur **Installer**.
2. Logiciel absent du catalogue : créer une demande en précisant le nom, la version, l'usage professionnel et l'éditeur. Le support vérifie la licence et la sécurité avant de l'ajouter.
3. Ne jamais installer une version « portable » téléchargée sur Internet pour contourner la restriction.

## Vérification

Le logiciel apparaît dans le menu Démarrer et se lance.

## Escalader si

L'installation depuis le catalogue échoue : transmettre le nom du logiciel et l'heure au N2 (ENTRA-014).

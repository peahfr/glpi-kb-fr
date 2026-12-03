---
id: VIRT-009
titre: "Restaurer un fichier depuis les versions précédentes (clichés instantanés Windows)"
categorie: "Virtualisation et sauvegarde > Restauration de fichiers"
niveau: N1
faq: false
mots_cles: [versions précédentes, clichés instantanés, shadow copy, VSS, fichier écrasé, restaurer fichier serveur]
systemes: [Windows Server, Windows 10/11]
references: ["vssadmin list shadows"]
maj: 2026-12
---

## Symptômes

Un utilisateur a supprimé ou écrasé un fichier sur un **partage réseau** et demande sa restauration.

## Diagnostic

1. Chemin exact du fichier ou dossier, et date/heure de la dernière version correcte.
2. Les clichés instantanés sont-ils activés sur le volume du serveur ? (Propriétés du volume > onglet **Clichés instantanés**.)

## Résolution

1. Dans l'Explorateur, clic droit sur le **dossier parent** (ou sur le fichier s'il existe encore) > **Propriétés** > onglet **Versions précédentes**.
2. Choisir la version datée, puis **Ouvrir** pour vérifier son contenu.
3. **Copier** vers un autre emplacement (recommandé, pour ne rien écraser) ou **Restaurer** pour remplacer.
4. Si aucune version n'apparaît ou si la date voulue est trop ancienne : demander une restauration depuis la sauvegarde (N2).

Pour activer les clichés (N2) : Propriétés du volume > **Clichés instantanés** > **Activer**, planification 2 fois par jour, espace réservé 10-15 %. Ce n'est **pas** une sauvegarde (même disque), mais cela couvre la majorité des erreurs de manipulation.

## Vérification

L'utilisateur retrouve le fichier dans la bonne version.

## Escalader si

Nombreux fichiers renommés avec une extension inconnue : rançongiciel possible (SEC-003).

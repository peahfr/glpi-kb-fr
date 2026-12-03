---
id: POSTE-001
titre: "Le PC est lent"
categorie: "Poste de travail Windows > Performances"
niveau: N1
faq: false
mots_cles: [PC lent, lenteur, ordinateur lent, gestionnaire des tâches, démarrage lent, disque 100%]
systemes: [Windows 10/11]
references: ["Gestionnaire des tâches (Ctrl+Maj+Échap)", "resmon"]
maj: 2026-12
---

## Symptômes

L'utilisateur signale que « tout rame » : ouverture des applications lente, figeages, ventilateur bruyant.

## Diagnostic

1. Depuis quand ? Après une mise à jour, l'installation d'un logiciel, ou progressivement ?
2. Ouvrir le **Gestionnaire des tâches** (`Ctrl + Maj + Échap`) > onglet **Processus**, trier par **Processeur**, **Mémoire** puis **Disque**.
3. Onglet **Performances** : mémoire utilisée > 90 % ? disque à 100 % en continu ?
4. Vérifier l'espace libre sur `C:` (POSTE-002) et le temps depuis le dernier redémarrage (onglet Performances > Processeur > *Temps d'activité*).

## Causes probables

- PC jamais redémarré depuis des semaines (le démarrage rapide ne remet pas tout à zéro).
- Navigateur avec des dizaines d'onglets, Teams + Outlook + Excel lourds sur 8 Go de RAM.
- Analyse antivirus ou mise à jour Windows en cours.
- Disque presque plein, ou disque dur mécanique en fin de vie.

## Résolution

1. **Redémarrer** (et non arrêter) le PC.
2. Fermer les applications inutiles ; désactiver les programmes superflus dans Gestionnaire des tâches > **Démarrage**.
3. Laisser se terminer les mises à jour Windows en cours, puis redémarrer.
4. Libérer de l'espace disque (POSTE-002).
5. Vérifier l'état du disque : `wmic diskdrive get model,status` ou `Get-PhysicalDisk | Select FriendlyName, MediaType, HealthStatus`.

## Vérification

Après redémarrage, le processeur au repos est sous 10-15 % et la mémoire sous 70 %.

## Escalader si

Disque en état *Warning*/*Unhealthy*, mémoire saturée en permanence avec un usage normal (demande de matériel), ou processus inconnu consommant beaucoup de ressources (SEC-005).

---
id: VIRT-010
titre: "Vérifier sa stratégie de sauvegarde (3-2-1-1-0 et immuabilité)"
categorie: "Virtualisation et sauvegarde > Stratégie de sauvegarde"
niveau: N2
faq: false
mots_cles: [3-2-1, immuabilité, sauvegarde hors ligne, rançongiciel, référentiel durci, Object Lock, air gap]
systemes: [Toutes solutions de sauvegarde]
references: ["Guide ANSSI de remédiation aux rançongiciels (sauvegardes)"]
maj: 2026-12
---

## Symptômes

Audit, assurance cyber ou suite à un incident : la stratégie de sauvegarde doit résister à un rançongiciel qui cible aussi les sauvegardes.

## Diagnostic

Vérifier la règle **3-2-1-1-0** :
- **3** copies des données (production + 2 sauvegardes) ;
- **2** supports différents ;
- **1** copie hors site ;
- **1** copie **immuable ou hors ligne** (non modifiable même avec des droits administrateur) ;
- **0** erreur lors des tests de restauration (VIRT-008).

Points de faiblesse fréquents : serveur de sauvegarde joint au domaine avec les mêmes administrateurs, référentiel en partage SMB accessible depuis la production, console de sauvegarde exposée, aucune copie immuable.

## Résolution

1. Copie immuable : référentiel Linux durci (Veeam Hardened Repository), stockage objet avec **Object Lock** (S3 en mode conformité, Azure Blob immuable), bande éjectée.
2. Isoler l'infrastructure de sauvegarde : serveur **hors domaine** ou dans un domaine dédié, MFA sur la console, comptes distincts, réseau filtré.
3. Chiffrer les sauvegardes et conserver la clé hors de l'infrastructure.
4. Documenter le plan de reprise (ordre de restauration : AD/DNS, puis bases, puis applications).

## Vérification

Chaque système critique dispose d'une copie immuable récente et d'un test de restauration réussi.

## Escalader si

Absence totale de copie hors ligne/immuable : risque majeur à porter à la direction.

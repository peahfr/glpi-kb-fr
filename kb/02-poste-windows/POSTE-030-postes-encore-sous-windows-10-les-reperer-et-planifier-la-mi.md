---
id: POSTE-030
titre: "Postes encore sous Windows 10 : les repérer et planifier la migration"
categorie: "Poste de travail Windows > Gestion de parc"
niveau: N2
faq: false
mots_cles: [Windows 10, fin de support, Windows 11, ESU, migration, TPM 2.0, inventaire]
systemes: [Windows 10, Windows 11, GLPI, Intune]
references: ["https://learn.microsoft.com/windows/whats-new/extended-security-updates"]
maj: 2026-12
---

## Symptômes

Des postes tournent encore sous Windows 10, dont le support standard a pris fin le 14 octobre 2025 : ils ne reçoivent plus de correctifs de sécurité, sauf souscription au programme de mises à jour étendues (ESU).

## Diagnostic

1. Inventaire : GLPI (filtre sur le système d'exploitation) ou Intune (*Appareils › Windows*, colonne version).
2. Compatibilité Windows 11 : processeur pris en charge, **TPM 2.0**, démarrage sécurisé (UEFI). Le rapport de compatibilité d'Intune (*Windows Autopatch* / *Rapports*) ou l'application *Contrôle d'intégrité du PC* l'indiquent.
3. Postes sous ESU : vérifier la date de fin de la licence ESU souscrite.

## Résolution

1. Postes compatibles : mise à niveau vers Windows 11 (mise à jour de fonctionnalité via Windows Update for Business, Intune ou Configuration Manager), en commençant par un groupe pilote.
2. Postes incompatibles : planifier leur remplacement ; en attendant, ESU si souscrit, et isolement réseau renforcé.
3. Tester les applications métier sur Windows 11 avant la généralisation.
4. Mettre à jour l'inventaire après chaque migration.

## Vérification

Le rapport d'inventaire ne montre plus de Windows 10 hors ESU.

## Escalader si

Applications métier incompatibles avec Windows 11 : à remonter au responsable applicatif avec un plan (mise à jour éditeur, virtualisation).

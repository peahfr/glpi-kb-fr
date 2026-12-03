---
id: IMP-003
titre: "Ajouter une imprimante réseau sur un poste"
categorie: "Impression et périphériques > Imprimantes"
niveau: N1
faq: true
mots_cles: [ajouter imprimante, imprimante réseau, serveur d'impression, installer imprimante, copieur]
systemes: [Windows 10/11]
references: ["Paramètres > Bluetooth et appareils > Imprimantes et scanners"]
maj: 2026-12
---

## Symptômes

Vous devez imprimer sur une imprimante ou un copieur qui n'apparaît pas dans votre liste.

## Diagnostic

Repérez le nom de l'imprimante (étiquette collée sur l'appareil, ex. `COPIEUR-RDC`) et le nom du serveur d'impression indiqué par le support.

## Résolution

**Méthode la plus simple (serveur d'impression)** :
1. `Windows + R`, tapez `\\NOM-DU-SERVEUR` puis Entrée.
2. Double-cliquez sur l'imprimante voulue : elle s'installe automatiquement.

**Depuis les paramètres** :
1. **Paramètres** > **Bluetooth et appareils** > **Imprimantes et scanners** > **Ajouter un appareil**.
2. Choisissez l'imprimante dans la liste, ou cliquez sur **Ajouter manuellement** et indiquez `\\NOM-DU-SERVEUR\COPIEUR-RDC`.
3. Pour la définir par défaut : cliquez dessus > **Définir par défaut** (désactivez d'abord « Laisser Windows gérer mon imprimante par défaut »).

## Vérification

Imprimez une page de test depuis les propriétés de l'imprimante.

## Escalader si

Message « Vous devez être administrateur » pendant l'installation : contactez le support (voir IMP-007).

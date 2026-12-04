---
id: NET-033
titre: "Interface réseau avec erreurs CRC ou input errors"
categorie: "Réseau > Commutation"
niveau: N2
faq: false
mots_cles: [CRC, input errors, câble, duplex, TDR, test câble, perte de paquets]
systemes: [Cisco IOS, IOS-XE, commutateurs]
references: ["https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

Lenteurs ou coupures sur un poste, un serveur ou un lien entre commutateurs ; la supervision montre des erreurs sur l'interface.

## Diagnostic

```text
show interfaces Gi1/0/5
show interfaces counters errors
test cable-diagnostics tdr interface Gi1/0/5
show cable-diagnostics tdr interface Gi1/0/5
```

- `CRC` / `input errors` qui augmentent : signal dégradé (câble, connecteur, optique, interférences).
- `late collisions` : duplex incohérent entre les deux extrémités.
- Le test TDR indique l'état de chaque paire et la distance d'un éventuel défaut.

## Causes probables

- Câble abîmé, mal serti, trop long (> 100 m en cuivre) ou de catégorie insuffisante.
- Jarretière ou prise murale défectueuse.
- Module optique (SFP) défaillant ou fibre sale.
- Duplex forcé d'un côté et automatique de l'autre.

## Résolution

1. Remplacer la jarretière, changer de port pour isoler l'élément en cause.
2. Fibre : nettoyer les connecteurs, vérifier les niveaux optiques (`show interfaces transceiver`), remplacer le SFP.
3. Laisser les deux extrémités en négociation automatique.
4. Remettre les compteurs à zéro après correction : `clear counters Gi1/0/5`.

## Vérification

Les compteurs d'erreurs n'augmentent plus après plusieurs heures d'utilisation normale.

## Escalader si

Le défaut est dans le câblage fixe (prise murale ↔ baie) : intervention d'un câbleur avec certification du lien.

---
id: FW-039
titre: "Stormshield SNS : cluster haute disponibilité dégradé"
categorie: "Pare-feu > Stormshield"
niveau: N3
faq: false
mots_cles: [Stormshield, haute disponibilité, HA, cluster, lien HA, synchronisation, basculement]
systemes: [Stormshield Network Security 4.x / 5.x]
references: ["https://documentation.stormshield.eu"]
maj: 2026-12
---

## Symptômes

Le tableau de bord signale un problème de haute disponibilité : membre passif absent, synchronisation en échec, ou basculement inattendu.

## Diagnostic

1. *Monitoring › Haute disponibilité* : état de chaque membre, qualité calculée, état du ou des liens HA.
2. Journaux système autour de l'heure du basculement.
3. Vérifier les versions de firmware des deux membres.

## Causes probables

- Lien HA (dédié) coupé ou instable.
- Interface surveillée sans lien sur l'un des membres, qui fait baisser sa qualité.
- Versions différentes après une mise à jour partielle.
- Modification effectuée sur le membre passif.

## Résolution

1. Réparer le lien HA ou l'interface en cause.
2. Remettre les deux membres sur la même version.
3. Relancer la synchronisation depuis le membre actif (menu de haute disponibilité).

## Vérification

Les deux membres apparaissent, synchronisés, avec une qualité identique.

## Escalader si

Basculements répétés sans cause apparente : ouvrir un ticket auprès du support Stormshield avec le rapport système.

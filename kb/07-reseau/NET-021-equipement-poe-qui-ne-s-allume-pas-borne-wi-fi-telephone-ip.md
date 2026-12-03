---
id: NET-021
titre: "Équipement PoE qui ne s'allume pas (borne Wi-Fi, téléphone IP, caméra)"
categorie: "Réseau > Commutation"
niveau: N2
faq: false
mots_cles: [PoE, power over ethernet, budget PoE, 802.3af, 802.3at, 802.3bt, show power inline, téléphone IP éteint]
systemes: [Cisco, Aruba, HPE, UniFi]
references: ["show power inline"]
maj: 2026-12
---

## Symptômes

Téléphone IP, borne Wi-Fi ou caméra branché sur le commutateur mais éteint ou qui redémarre en boucle.

## Diagnostic

```
show power inline                      ! budget total, consommation, état par port
show power inline Gi1/0/12 detail
show logging | include POWER|ILPOWER
```

## Causes probables

- **Budget PoE du commutateur épuisé** : les derniers équipements branchés ne sont pas alimentés.
- Équipement qui exige plus que ce que le port fournit (borne Wi-Fi 6/7 en 802.3at/bt sur un port 802.3af).
- PoE désactivé sur le port, câble trop long ou de mauvaise qualité.
- Injecteur ou commutateur non PoE intercalé.

## Résolution

1. Activer le PoE sur le port (`power inline auto`).
2. Libérer du budget (priorités PoE : `power inline priority high` pour les équipements critiques sur certains modèles), ou répartir sur un autre commutateur.
3. Vérifier la classe demandée par l'équipement et brancher sur un port compatible (PoE+ / PoE++).
4. Redémarrer l'alimentation du port : `shutdown` / `no shutdown` (l'équipement redémarre).
5. Tester avec un câble court et neuf.

## Vérification

`show power inline` montre l'équipement alimenté (« on ») avec sa classe, et il fonctionne.

## Escalader si

Budget PoE structurellement insuffisant : remplacement du commutateur ou alimentation supplémentaire.

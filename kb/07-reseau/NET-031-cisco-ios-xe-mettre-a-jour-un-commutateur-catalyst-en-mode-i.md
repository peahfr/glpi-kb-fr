---
id: NET-031
titre: "Cisco IOS-XE : mettre à jour un commutateur Catalyst en mode install"
categorie: "Réseau > Cisco IOS / IOS-XE"
niveau: N3
faq: false
mots_cles: [Cisco, IOS-XE, mise à jour, install add activate commit, Catalyst 9000, firmware]
systemes: [Cisco Catalyst 9200 / 9300 / 9500, IOS-XE 17.x]
references: ["https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

Un avis de sécurité Cisco impose une mise à jour, ou la version installée n'est plus maintenue.

## Diagnostic

```text
show version
show install summary
dir flash:
```

Vérifier le mode de démarrage (`install` recommandé sur Catalyst 9000), l'espace libre en flash et la version recommandée par Cisco (*suggested release*).

## Résolution

1. Sauvegarder la configuration (NET-030).
2. Libérer l'espace : `install remove inactive`.
3. Copier l'image : `copy scp://svc-backup@10.0.10.5/cat9k_iosxe.17.xx.yy.SPA.bin flash:`.
4. Installer en une étape (le commutateur redémarre) :

```text
install add file flash:cat9k_iosxe.17.xx.yy.SPA.bin activate commit
```

5. En pile (StackWise), la commande met à jour tous les membres.

## Vérification

`show version` affiche la nouvelle version, `show install summary` indique l'état `C` (committed), et tous les membres de la pile sont prêts (`show switch`).

## Escalader si

Le commutateur ne redémarre pas correctement : console, prompt `switch:`, démarrage sur l'image précédente, puis ticket TAC.

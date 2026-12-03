---
id: NET-019
titre: "Débit réseau anormalement faible : iperf3 et négociation de lien"
categorie: "Réseau > Performances"
niveau: N2
faq: false
mots_cles: [débit faible, iperf3, duplex mismatch, 100 Mbit/s, ethtool, câble, CRC, négociation]
systemes: [Linux, Windows, commutateurs]
references: ["man iperf3", "man ethtool"]
maj: 2026-12
---

## Symptômes

Copies de fichiers lentes entre deux machines, débit bien inférieur à la capacité du lien.

## Diagnostic

1. Mesurer le débit réseau pur, sans disque ni application :

```bash
iperf3 -s                         # sur le serveur
iperf3 -c serveur -t 20 -P 4      # sur le client (4 flux parallèles)
iperf3 -c serveur -t 20 -R        # sens inverse
```

2. Vitesse et duplex négociés :

```bash
ethtool eth0 | grep -E "Speed|Duplex"
```

   Windows : `Get-NetAdapter | Select Name, LinkSpeed`. Commutateur : `show interfaces Gi1/0/12 status`.
3. Erreurs : `show interfaces` (CRC, *runts*, *late collisions*), `ethtool -S eth0 | grep -i err`.

## Causes probables

- Lien négocié à **100 Mbit/s** au lieu de 1 Gbit/s : câble abîmé ou de mauvaise catégorie, seulement 2 paires connectées, prise murale défectueuse.
- **Duplex mismatch** (un côté forcé, l'autre en auto) : erreurs et *late collisions*, débit très faible.
- Erreurs CRC : câble, connecteur ou interférences.
- Débit iperf correct mais copie lente : le problème est le disque, SMB ou l'antivirus, pas le réseau.

## Résolution

1. Remplacer le câble/cordon, tester une autre prise.
2. Configurer les **deux** extrémités en négociation automatique (ne jamais forcer d'un seul côté).
3. Mettre à jour le pilote de la carte réseau.

## Vérification

`iperf3` atteint 90-95 % du débit nominal (≈ 940 Mbit/s sur un lien gigabit).

## Escalader si

Débit faible uniquement sur un lien inter-sites : capacité ou QoS de l'opérateur.

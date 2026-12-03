---
id: VIRT-002
titre: "Proxmox : cluster sans quorum, VM impossibles à gérer"
categorie: "Virtualisation et sauvegarde > Proxmox VE"
niveau: N3
faq: false
mots_cles: [Proxmox, quorum, pvecm, corosync, cluster, /etc/pve lecture seule, expected votes]
systemes: [Proxmox VE 8/9]
references: ["man pvecm", "journalctl -u corosync"]
maj: 2026-12
---

## Symptômes

Après la perte d'un ou plusieurs nœuds : impossible de démarrer des VM ou de modifier la configuration ; `/etc/pve` est en lecture seule ; message `cluster not ready - no quorum?`.

## Diagnostic

```bash
pvecm status                  # Quorate: Yes/No, Expected votes, Total votes
journalctl -u corosync -n 50
corosync-cfgtool -s           # état des liens
```

Le quorum exige plus de la moitié des votes : un cluster de 2 nœuds perd le quorum dès qu'un nœud tombe (d'où l'intérêt d'un **QDevice** ou d'un 3e nœud).

## Causes probables

- Nœuds éteints ou en panne.
- Réseau corosync coupé ou saturé (même réseau que le stockage ou les sauvegardes).

## Résolution

1. Rétablir les nœuds manquants ou le réseau corosync : le quorum revient automatiquement.
2. **Dépannage temporaire** sur le nœud survivant, en étant certain que l'autre nœud est réellement arrêté (sinon risque de démarrer deux fois la même VM et de corrompre ses disques) :

```bash
pvecm expected 1
```

3. Durablement : ajouter un QDevice (`pvecm qdevice setup <IP>`) pour les clusters à nombre pair, et dédier un réseau à corosync (idéalement deux liens).

## Vérification

`pvecm status` affiche `Quorate: Yes`.

## Escalader si

Corruption de la configuration du cluster ou nœud à retirer définitivement (`pvecm delnode`) : opération à préparer avec soin.

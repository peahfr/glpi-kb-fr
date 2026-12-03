---
id: VIRT-001
titre: "Proxmox : « VM is locked (backup) » ou VM verrouillée"
categorie: "Virtualisation et sauvegarde > Proxmox VE"
niveau: N2
faq: false
mots_cles: [Proxmox, VM is locked, qm unlock, verrou backup, snapshot, migrate, pve]
systemes: [Proxmox VE 8/9]
references: ["man qm"]
maj: 2026-12
---

## Symptômes

Impossible de démarrer, arrêter ou modifier une VM : `VM 105 is locked (backup)` (ou `snapshot`, `migrate`, `clone`).

## Diagnostic

1. Une sauvegarde, une migration ou un instantané est-il **réellement** en cours ? Consulter la liste des tâches (bas de l'interface) et :

```bash
ps aux | grep -E "vzdump|qm (migrate|snapshot)" | grep -v grep
grep lock /etc/pve/qemu-server/105.conf
```

2. Le verrou peut rester après une sauvegarde interrompue (stockage de sauvegarde injoignable, nœud redémarré).

## Résolution

1. Si une tâche tourne encore : attendre ou l'arrêter proprement depuis l'interface (bouton **Arrêter** de la tâche).
2. Si aucune tâche n'est active : lever le verrou :

```bash
qm unlock 105            # conteneur LXC : pct unlock 105
```

3. Après une sauvegarde interrompue, vérifier qu'aucun instantané temporaire `vzdump` ne subsiste (`qm listsnapshot 105`) et que le stockage de sauvegarde est sain.

## Vérification

La VM démarre ou s'arrête normalement ; la prochaine sauvegarde planifiée réussit.

## Escalader si

Le verrou revient à chaque sauvegarde : stockage de sauvegarde (PBS, NFS) à diagnostiquer.

---
id: VIRT-017
titre: "Proxmox : la sauvegarde vzdump ou Proxmox Backup Server échoue"
categorie: "Virtualisation et sauvegarde > Proxmox"
niveau: N2
faq: false
mots_cles: [Proxmox, vzdump, Proxmox Backup Server, PBS, sauvegarde échouée, datastore plein, fingerprint]
systemes: [Proxmox VE 8 / 9, Proxmox Backup Server 3 / 4]
references: ["https://pve.proxmox.com/pve-docs/", "https://pbs.proxmox.com/docs/"]
maj: 2026-12
---

## Symptômes

Le courriel de rapport indique des sauvegardes en erreur, ou la tâche reste bloquée.

## Diagnostic

1. Journal de la tâche : *Datacenter* › *Tâches* (ou nœud › *Historique des tâches*), ouvrir la tâche en échec.
2. Messages fréquents :
   - `VM is locked (backup)` : une sauvegarde précédente s'est mal terminée (VIRT-001) ;
   - `no space left on device` : stockage de sauvegarde plein ;
   - erreur de certificat ou d'empreinte (*fingerprint*) vers PBS ;
   - délai d'attente du *freeze* du système invité (agent QEMU).

## Résolution

1. Déverrouiller la VM si aucune sauvegarde n'est en cours : `qm unlock <vmid>`.
2. PBS plein : vérifier les règles de rétention (*prune*), lancer le nettoyage (*garbage collection*), ajouter de l'espace ; l'espace n'est libéré qu'après le GC.
3. Empreinte modifiée (certificat PBS renouvelé) : mettre à jour l'empreinte dans *Datacenter › Stockage* › entrée PBS.
4. Agent QEMU : vérifier qu'il est installé et démarré dans la VM, ou désactiver l'option pour cette VM.
5. Relancer la sauvegarde manuellement pour la VM concernée.

## Vérification

La sauvegarde suivante est « OK » et une restauration de test fonctionne (VIRT-008).

## Escalader si

Erreurs de lecture sur le datastore PBS : lancer une vérification (*verify*) et contrôler les disques du serveur de sauvegarde.

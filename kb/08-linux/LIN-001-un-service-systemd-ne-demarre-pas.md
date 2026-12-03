---
id: LIN-001
titre: "Un service systemd ne démarre pas"
categorie: "Linux > systemd"
niveau: N2
faq: false
mots_cles: [systemd, systemctl, service failed, journalctl, "Job for … failed", unit, start-limit-hit]
systemes: [Debian 12/13, Ubuntu 22.04/24.04, RHEL 9]
references: ["man systemctl", "man journalctl", "man systemd.service"]
maj: 2026-12
---

## Symptômes

`Job for nginx.service failed because the control process exited with error code`, ou service en état `failed` / `activating (auto-restart)`.

## Diagnostic

```bash
systemctl status nginx --no-pager -l
journalctl -u nginx -b --no-pager -n 100
systemctl cat nginx               # fichier d'unité effectif (avec les surcharges)
```

Les dernières lignes du journal donnent presque toujours la cause : erreur de syntaxe, port occupé, fichier introuvable, droits.

## Causes probables

- Erreur dans la configuration de l'application (tester avec sa commande de validation : `nginx -t`, `apachectl configtest`, `sshd -t`, `named-checkconf`…).
- Port déjà utilisé (LIN-019).
- Droits sur un fichier ou répertoire, utilisateur du service inexistant.
- `start-limit-hit` : trop de redémarrages successifs.

## Résolution

1. Corriger la cause indiquée par le journal.
2. Après modification d'un fichier d'unité : `systemctl daemon-reload`.
3. Remettre à zéro le compteur d'échecs : `systemctl reset-failed nginx`.
4. Démarrer et activer au boot : `systemctl enable --now nginx`.
5. Pour surcharger une unité sans modifier le fichier du paquet : `systemctl edit nginx` (crée un *drop-in* dans `/etc/systemd/system/nginx.service.d/`).

## Vérification

`systemctl is-active nginx` renvoie `active` et `systemctl --failed` n'affiche plus le service.

## Escalader si

Le service plante sans message exploitable : activer le mode debug de l'application et transmettre au N3 / à l'éditeur.

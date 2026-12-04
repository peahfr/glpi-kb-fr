---
id: LIN-036
titre: "Donner des droits sudo limités à un utilisateur ou à un groupe"
categorie: "Linux > Utilisateurs et droits"
niveau: N2
faq: false
mots_cles: [sudo, sudoers, visudo, droits limités, moindre privilège, sudoers.d]
systemes: [Debian, Ubuntu, RHEL, Rocky Linux]
references: ["https://www.sudo.ws/docs/man/sudoers.man/"]
maj: 2026-12
---

## Symptômes

Une équipe (support, développeurs) doit pouvoir redémarrer un service ou lire des journaux, sans obtenir un accès root complet.

## Diagnostic

Lister les droits actuels d'un utilisateur : `sudo -l -U jdupont`.

## Résolution

1. Créer un fichier dédié, **toujours avec visudo** (qui vérifie la syntaxe avant d'enregistrer) :

```bash
visudo -f /etc/sudoers.d/support-web
```

2. Exemple, pour le groupe `support-web` :

```text
%support-web ALL=(root) /usr/bin/systemctl restart nginx, /usr/bin/systemctl status nginx, /usr/bin/journalctl -u nginx *
```

3. Utiliser des **chemins absolus** ; éviter de donner accès à des commandes qui permettent d'obtenir un shell (éditeurs, `less`, `find`, `tar` sans restriction, scripts modifiables par l'utilisateur).
4. Ajouter l'utilisateur au groupe : `usermod -aG support-web jdupont` (nouvelle connexion nécessaire).
5. Pour un usage complet, voir LIN-027.

## Vérification

`sudo -l` (en tant que l'utilisateur) liste uniquement les commandes prévues, et une autre commande est refusée.

## Escalader si

Beaucoup de serveurs à gérer : centraliser les règles sudo (FreeIPA, Ansible) plutôt que de les modifier serveur par serveur.

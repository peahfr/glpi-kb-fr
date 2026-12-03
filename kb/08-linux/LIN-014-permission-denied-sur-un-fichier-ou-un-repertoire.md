---
id: LIN-014
titre: "« Permission denied » sur un fichier ou un répertoire"
categorie: "Linux > Droits et utilisateurs"
niveau: N2
faq: false
mots_cles: [Permission denied, chmod, chown, droits, namei, ACL, getfacl, umask]
systemes: [Debian, Ubuntu, RHEL]
references: ["man namei", "man chmod", "man setfacl"]
maj: 2026-12
---

## Symptômes

Un utilisateur ou un service (www-data, nginx, postgres) obtient `Permission denied` en lisant ou en écrivant un fichier.

## Diagnostic

```bash
namei -l /var/www/site/uploads/fichier.jpg   # droits de CHAQUE répertoire du chemin
id www-data                                  # groupes de l'utilisateur
getfacl /var/www/site/uploads                # ACL éventuelles
sudo -u www-data test -w /var/www/site/uploads && echo écriture_ok
```

Il faut le droit `x` (traversée) sur **tous** les répertoires parents, pas seulement sur le dernier.

## Causes probables

- Fichier appartenant à root après une copie ou un déploiement fait en root.
- Répertoire parent sans droit de traversée.
- SELinux/AppArmor (droits Unix corrects mais accès refusé : LIN-021).
- Système de fichiers monté avec `noexec` ou en lecture seule.

## Résolution

1. Rendre la propriété au bon utilisateur : `chown -R www-data:www-data /var/www/site/uploads`.
2. Droits standards : répertoires `755` (ou `750`), fichiers `644` (ou `640`) :

```bash
find /var/www/site -type d -exec chmod 755 {} +
find /var/www/site -type f -exec chmod 644 {} +
```

3. Partage entre utilisateurs d'un groupe : `chmod g+s` sur le répertoire (héritage du groupe) et ACL par défaut : `setfacl -d -m g:equipe:rwx /srv/partage`.
4. **Ne jamais appliquer `chmod 777`** : cela masque le problème et crée une faille.

## Vérification

`sudo -u <utilisateur> test -r/-w` réussit et l'application fonctionne.

## Escalader si

Droits corrects mais refus persistant : vérifier SELinux/AppArmor (LIN-021).

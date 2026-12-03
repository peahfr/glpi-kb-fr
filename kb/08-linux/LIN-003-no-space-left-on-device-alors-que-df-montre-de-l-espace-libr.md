---
id: LIN-003
titre: "« No space left on device » alors que df montre de l'espace libre (inodes épuisés)"
categorie: "Linux > Stockage"
niveau: N2
faq: false
mots_cles: [inodes, df -i, No space left on device, petits fichiers, sessions PHP, file d'attente mail]
systemes: [Debian, Ubuntu, RHEL]
references: ["man df"]
maj: 2026-12
---

## Symptômes

Impossible de créer des fichiers (`No space left on device`) alors que `df -h` indique encore de l'espace.

## Diagnostic

```bash
df -i                                                    # IUse% à 100 %
for d in /var/* /tmp /home/*; do echo "$(find "$d" -xdev 2>/dev/null | wc -l) $d"; done | sort -n | tail
```

## Causes probables

- Millions de petits fichiers : sessions PHP (`/var/lib/php/sessions`), cache applicatif, file d'attente de messagerie (`/var/spool/postfix`), fichiers temporaires d'un script en boucle.

## Résolution

1. Supprimer les fichiers inutiles du répertoire identifié, par lots pour éviter « Argument list too long » :

```bash
find /var/lib/php/sessions -type f -mmin +1440 -delete
```

2. Corriger la cause (tâche de nettoyage des sessions, script défaillant, file mail bloquée : `postsuper -d ALL deferred` après analyse).
3. Si le système de fichiers manque structurellement d'inodes (ext4 créé avec peu d'inodes), le recréer avec un ratio adapté (`mkfs.ext4 -i 8192`) lors d'une migration, ou utiliser XFS qui alloue les inodes dynamiquement.

## Vérification

`df -i` repasse sous 80 % et l'application écrit de nouveau.

## Escalader si

Les fichiers réapparaissent rapidement : bug applicatif à remonter aux développeurs.

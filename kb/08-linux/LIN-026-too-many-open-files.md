---
id: LIN-026
titre: "« Too many open files »"
categorie: "Linux > Performances"
niveau: N2
faq: false
mots_cles: [Too many open files, ulimit, nofile, LimitNOFILE, descripteurs de fichiers, EMFILE]
systemes: [Debian, Ubuntu, RHEL]
references: ["man limits.conf", "man systemd.exec"]
maj: 2026-12
---

## Symptômes

L'application journalise `Too many open files` (EMFILE), refuse de nouvelles connexions ou cesse d'écrire.

## Diagnostic

```bash
cat /proc/<PID>/limits | grep "open files"      # limite effective du processus
ls /proc/<PID>/fd | wc -l                       # nombre actuellement ouvert
cat /proc/sys/fs/file-nr                        # total système
```

## Causes probables

- Limite par défaut trop basse (1024) pour un serveur web, une base ou un broker très sollicité.
- Fuite de descripteurs (connexions jamais fermées) : le nombre croît sans cesse.

## Résolution

1. Pour un **service systemd** (les limites de `/etc/security/limits.conf` ne s'appliquent pas aux services) :

```bash
systemctl edit nginx
# [Service]
# LimitNOFILE=65535
systemctl daemon-reload && systemctl restart nginx
```

   Certaines applications ont aussi leur propre paramètre (`worker_rlimit_nofile` pour nginx, `open_files_limit` pour MariaDB).
2. Pour les sessions utilisateur : `/etc/security/limits.d/90-nofile.conf` avec `appuser soft nofile 65535` et `hard nofile 65535`.
3. Limite système (rarement nécessaire) : `fs.file-max` via `/etc/sysctl.d/`.
4. Fuite : surveiller l'évolution de `ls /proc/<PID>/fd | wc -l` et remonter le bug.

## Vérification

`/proc/<PID>/limits` affiche la nouvelle valeur et l'erreur ne réapparaît pas.

## Escalader si

Le nombre de descripteurs croît indéfiniment : bug applicatif.

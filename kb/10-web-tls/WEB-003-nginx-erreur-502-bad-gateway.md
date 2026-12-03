---
id: WEB-003
titre: "nginx : erreur 502 Bad Gateway"
categorie: "Serveurs web et certificats > nginx"
niveau: N2
faq: false
mots_cles: [502 Bad Gateway, nginx, upstream, connect() failed, PHP-FPM, proxy_pass, backend down]
systemes: [nginx, PHP-FPM, applications Node/Python/Java]
references: ["/var/log/nginx/error.log"]
maj: 2026-12
---

## Symptômes

La page affiche `502 Bad Gateway`.

## Diagnostic

```bash
tail -n 50 /var/log/nginx/error.log
```

Messages typiques :
- `connect() failed (111: Connection refused) while connecting to upstream` → le backend n'écoute pas ;
- `connect() to unix:/run/php/php8.2-fpm.sock failed (2: No such file or directory)` → mauvais socket PHP-FPM ou service arrêté ;
- `(13: Permission denied)` → droits sur le socket ou SELinux (LIN-021) ;
- `upstream prematurely closed connection` → le backend plante pendant la requête.

## Résolution

1. Vérifier le backend : `systemctl status php8.2-fpm` (ou l'application), `ss -tlnp` / `ls -l /run/php/`.
2. Aligner `fastcgi_pass` / `proxy_pass` avec l'adresse réelle du backend (version de PHP après mise à niveau !).
3. Droits du socket PHP-FPM : dans le pool, `listen.owner = www-data`, `listen.group = www-data`.
4. Backend qui plante : lire ses propres journaux (PHP-FPM : `/var/log/php8.2-fpm.log`, application).
5. Backend saturé (tous les workers occupés) : voir WEB-008.

## Vérification

`curl -I https://site.fr` renvoie `200` (ou le code attendu).

## Escalader si

Le backend applicatif plante sur certaines requêtes : remonter aux développeurs avec l'heure et l'URL.

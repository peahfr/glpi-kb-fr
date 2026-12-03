---
id: WEB-008
titre: "PHP-FPM saturé : « server reached pm.max_children setting »"
categorie: "Serveurs web et certificats > PHP"
niveau: N2
faq: false
mots_cles: [PHP-FPM, pm.max_children, server reached max_children, lenteur PHP, pool, GLPI lent, workers]
systemes: [PHP-FPM 8.x, nginx, Apache]
references: ["/var/log/php8.x-fpm.log", "Statut FPM (pm.status_path)"]
maj: 2026-12
---

## Symptômes

Site très lent ou 502/504 aux heures de pointe ; journal FPM : `WARNING: [pool www] server reached pm.max_children setting (5), consider raising it`. Typique des applications qui gardent un worker occupé longtemps (appels LLM dans GLPI AI, exports).

## Diagnostic

```bash
grep max_children /var/log/php*-fpm.log | tail
ps --no-headers -o rss -C php-fpm8.2 | awk '{s+=$1; n++} END {print n" workers, "s/n/1024" Mo en moyenne"}'
free -m
```

Calcul : `pm.max_children ≈ (RAM disponible pour PHP) / (mémoire moyenne d'un worker)`.

## Résolution

Dans le pool (`/etc/php/8.2/fpm/pool.d/www.conf`), exemple pour un serveur avec ~3 Go pour PHP et des workers de 70 Mo :

```
pm = dynamic
pm.max_children = 40
pm.start_servers = 8
pm.min_spare_servers = 4
pm.max_spare_servers = 12
pm.max_requests = 500          ; recycle les workers (limite les fuites mémoire)
```

Puis `php-fpm8.2 -t && systemctl reload php8.2-fpm`.

Pour une application qui fait des appels longs (IA, streaming), dédier un **pool séparé** à ces chemins pour qu'ils n'affament pas le reste du site. Activer OPcache s'il ne l'est pas.

## Vérification

Plus d'avertissement `max_children` ; temps de réponse stables en charge.

## Escalader si

La RAM ne permet pas assez de workers : ajouter de la mémoire ou répartir sur plusieurs serveurs.

---
id: WEB-005
titre: "Erreur 504 Gateway Timeout"
categorie: "Serveurs web et certificats > nginx"
niveau: N2
faq: false
mots_cles: [504 Gateway Timeout, upstream timed out, proxy_read_timeout, fastcgi_read_timeout, requête lente, max_execution_time]
systemes: [nginx, Apache, reverse proxy]
references: ["proxy_read_timeout", "fastcgi_read_timeout"]
maj: 2026-12
---

## Symptômes

Après une longue attente, la page affiche `504 Gateway Timeout` ; souvent sur des exports, rapports ou traitements lourds.

## Diagnostic

`error.log` : `upstream timed out (110: Connection timed out) while reading response header from upstream`. Le backend met plus de temps à répondre que ce que le proxy accepte (60 s par défaut dans nginx).

Mesurer le temps réel du traitement côté backend (journaux applicatifs, requêtes lentes en base : BDD-003).

## Résolution

1. **D'abord** traiter la lenteur : requête SQL non indexée, appel à une API externe lente, verrou.
2. Pour un traitement légitimement long, augmenter le délai sur l'emplacement concerné uniquement :

```
location /export/ {
    proxy_read_timeout 300s;        # reverse proxy HTTP
    fastcgi_read_timeout 300s;      # PHP-FPM
}
```

   et côté PHP : `max_execution_time` (et `request_terminate_timeout` du pool FPM).
3. Mieux : rendre le traitement asynchrone (file de tâches + notification à la fin).
4. Vérifier les délais de chaque maillon (équilibreur de charge cloud, WAF : souvent 60 s).

## Vérification

L'opération aboutit sans 504 et dans un temps acceptable.

## Escalader si

Lenteur applicative structurelle : analyse de performance par les développeurs.

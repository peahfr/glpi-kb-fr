---
id: WEB-004
titre: "nginx : erreur 413 Request Entity Too Large lors d'un envoi de fichier"
categorie: "Serveurs web et certificats > nginx"
niveau: N2
faq: false
mots_cles: [413 Request Entity Too Large, client_max_body_size, upload, envoi fichier, upload_max_filesize, post_max_size]
systemes: [nginx, PHP]
references: ["Directive client_max_body_size"]
maj: 2026-12
---

## Symptômes

L'envoi d'un fichier volumineux (pièce jointe GLPI, image, import CSV) échoue avec `413 Request Entity Too Large`.

## Diagnostic

nginx limite par défaut le corps des requêtes à **1 Mo**. Avec PHP, deux autres limites s'ajoutent.

## Résolution

1. **nginx** (dans `http`, `server` ou `location`) :

```
client_max_body_size 64M;
```

2. **PHP** (`/etc/php/8.x/fpm/php.ini` ou un fichier dans `conf.d/`) :

```
upload_max_filesize = 64M
post_max_size = 64M
```

3. Recharger : `nginx -t && systemctl reload nginx && systemctl reload php8.2-fpm`.
4. Si un reverse proxy, un équilibreur de charge ou un WAF est placé devant, augmenter aussi sa limite.
5. Application : vérifier sa propre limite (GLPI : Configuration > Générale > Taille maximale des fichiers).

## Vérification

L'envoi d'un fichier de la taille attendue réussit.

## Escalader si

Besoin de fichiers de plusieurs Go : prévoir un mécanisme d'envoi adapté (stockage objet, envoi par morceaux).

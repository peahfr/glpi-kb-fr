---
id: WEB-010
titre: "Erreur 403 Forbidden sur un site web"
categorie: "Serveurs web et certificats > nginx"
niveau: N2
faq: false
mots_cles: [403 Forbidden, permission denied, index manquant, autoindex, deny all, droits www-data]
systemes: [nginx, Apache]
references: ["/var/log/nginx/error.log"]
maj: 2026-12
---

## Symptômes

`403 Forbidden` sur tout le site ou sur certains chemins.

## Diagnostic

`error.log` :
- `directory index of "/var/www/site/" is forbidden` → pas de fichier index (`index.html`, `index.php`) et listage désactivé ;
- `open() "…" failed (13: Permission denied)` → droits Unix ou SELinux ;
- `access forbidden by rule` → règle `deny` / `Require` de la configuration.

## Résolution

1. Index manquant : déployer le fichier ou corriger la directive `index index.php index.html;`.
2. Droits : l'utilisateur du serveur web doit pouvoir traverser tous les répertoires et lire les fichiers (LIN-014) : `namei -l /var/www/site/index.php`.
3. SELinux : `restorecon -Rv /var/www/site` ou contexte adapté (LIN-021).
4. Règles : vérifier les `allow/deny` (nginx) ou `Require ip`/`Require all granted` (Apache), y compris dans `.htaccess`.

## Vérification

La page s'affiche avec un code `200`.

## Escalader si

403 renvoyé par un WAF ou un CDN en amont (page d'erreur différente de celle du serveur) : vérifier les règles du WAF.

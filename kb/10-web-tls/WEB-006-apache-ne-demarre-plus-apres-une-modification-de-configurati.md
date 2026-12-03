---
id: WEB-006
titre: "Apache ne démarre plus après une modification de configuration"
categorie: "Serveurs web et certificats > Apache"
niveau: N2
faq: false
mots_cles: [Apache, apache2, httpd, configtest, AH00526, Syntax error, a2ensite, a2enmod]
systemes: [Debian, Ubuntu, RHEL]
references: ["apachectl configtest", "man a2ensite"]
maj: 2026-12
---

## Symptômes

`systemctl restart apache2` échoue : `Job for apache2.service failed`.

## Diagnostic

```bash
apachectl configtest                # ou apache2ctl -t ; affiche le fichier et la ligne fautive
journalctl -u apache2 -n 30         # httpd sur RHEL
apachectl -S                        # vhosts chargés et leur ordre
```

Erreurs fréquentes : `AH00526: Syntax error`, module non activé (`Invalid command 'RewriteEngine'`), certificat introuvable, port déjà utilisé (LIN-019).

## Résolution

1. Corriger la ligne indiquée.
2. Activer le module manquant (Debian/Ubuntu) : `a2enmod rewrite ssl headers proxy_http`.
3. Activer/désactiver un site : `a2ensite site.conf`, `a2dissite 000-default.conf`.
4. **Toujours** tester avant de recharger : `apachectl configtest && systemctl reload apache2` (un `reload` ne coupe pas les connexions en cours).

## Vérification

`systemctl is-active apache2` renvoie `active` et le site répond.

## Escalader si

Comportement inattendu entre vhosts (mauvais site servi) : revoir l'ordre et les `ServerName`/`ServerAlias` avec `apachectl -S`.

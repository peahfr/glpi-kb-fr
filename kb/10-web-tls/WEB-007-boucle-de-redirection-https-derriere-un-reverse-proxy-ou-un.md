---
id: WEB-007
titre: "Boucle de redirection HTTPS derrière un reverse proxy ou un équilibreur de charge"
categorie: "Serveurs web et certificats > Reverse proxy"
niveau: N2
faq: false
mots_cles: [ERR_TOO_MANY_REDIRECTS, boucle de redirection, X-Forwarded-Proto, reverse proxy, terminaison TLS, load balancer]
systemes: [nginx, Apache, HAProxy, équilibreurs cloud]
references: ["En-tête X-Forwarded-Proto"]
maj: 2026-12
---

## Symptômes

Le navigateur affiche `ERR_TOO_MANY_REDIRECTS` (« redirigé à de trop nombreuses reprises »).

## Diagnostic

`curl -IL https://site.fr` montre la même URL en boucle.

Cause classique : le TLS est terminé sur le proxy, qui transmet la requête en **HTTP** au backend. L'application voit du HTTP, redirige vers HTTPS, le proxy renvoie en HTTP… à l'infini.

## Résolution

1. Sur le proxy, transmettre le schéma d'origine :

```
proxy_set_header X-Forwarded-Proto $scheme;
proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
proxy_set_header Host $host;
```

2. Sur le backend/l'application, faire confiance à cet en-tête **venant du proxy uniquement** :
   - Apache : `SetEnvIf X-Forwarded-Proto "https" HTTPS=on` ;
   - frameworks : option « trusted proxies » (Laravel, Django `SECURE_PROXY_SSL_HEADER`, Symfony) ;
   - WordPress/GLPI : configurer l'URL publique en `https://`.
3. Ne faire la redirection HTTP→HTTPS qu'à **un seul** endroit (de préférence sur le proxy).
4. Cloudflare : mode SSL *Full (strict)* et non *Flexible* si le backend redirige vers HTTPS.

## Vérification

`curl -IL https://site.fr` renvoie une seule réponse `200`.

## Escalader si

Chaîne de plusieurs proxys (CDN + WAF + équilibreur) : schématiser chaque maillon avant de modifier.

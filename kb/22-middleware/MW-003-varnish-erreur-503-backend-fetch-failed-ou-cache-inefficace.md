---
id: MW-003
titre: "Varnish : erreur 503 « Backend fetch failed » ou cache inefficace"
categorie: "Middleware, cache et messagerie > Varnish"
niveau: N3
faq: false
mots_cles: [Varnish, Backend fetch failed, 503 Guru Meditation, varnishlog, hit ratio, cookies, Cache-Control, VCL]
systemes: [Varnish Cache 7.x]
references: ["varnishlog", "varnishstat", "varnishadm backend.list"]
maj: 2026-12
---

## Symptômes

Page « Error 503 Backend fetch failed / Guru Meditation », ou au contraire un cache qui ne met presque rien en cache (le backend reste surchargé).

## Diagnostic

```bash
varnishadm backend.list                                  # état des backends (healthy/sick)
varnishlog -g request -q "RespStatus == 503"             # détail des requêtes en erreur
varnishstat -1 -f MAIN.cache_hit -f MAIN.cache_miss      # taux de succès du cache
varnishlog -g request -q "ReqURL ~ '^/produits'" -i ReqHeader,BerespHeader   # pourquoi pas en cache ?
```

## Causes probables

- **503** : backend arrêté ou *sick* (sonde de santé), délai `first_byte_timeout` dépassé, réponse du backend trop volumineuse pour l'espace de travail.
- **Cache inefficace** : présence de cookies dans la requête ou de `Set-Cookie` dans la réponse, `Cache-Control: private/no-cache` renvoyé par l'application, paramètres d'URL variables (traceurs marketing).

## Résolution

1. Rétablir le backend ; ajuster la sonde (`.probe`) et les délais (`.first_byte_timeout`) dans la définition du backend.
2. Dans la VCL, supprimer les cookies inutiles pour les ressources statiques et normaliser les URL :

```vcl
sub vcl_recv {
  if (req.url ~ "\.(css|js|png|jpg|svg|woff2)(\?.*)?$") { unset req.http.Cookie; }
  set req.url = regsuball(req.url, "(utm_[a-z]+|gclid|fbclid)=[^&]+&?", "");
}
```

3. Faire envoyer par l'application des en-têtes de cache corrects (`Cache-Control: public, max-age=…`).
4. Recharger la VCL sans coupure : `varnishreload`.

## Vérification

Plus de 503 ; taux de succès du cache nettement amélioré sur les pages cacheables.

## Escalader si

Contenu personnalisé servi à tort à d'autres utilisateurs : retirer immédiatement la règle de cache incriminée.

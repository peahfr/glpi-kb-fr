---
id: MW-004
titre: "HAProxy : « 503 Service Unavailable / No server is available to handle this request »"
categorie: "Middleware, cache et messagerie > HAProxy"
niveau: N3
faq: false
mots_cles: [HAProxy, 503, No server is available, backend DOWN, health check, option httpchk, stats, socket admin]
systemes: [HAProxy 2.8+/3.x]
references: ["haproxy -c -f /etc/haproxy/haproxy.cfg", "Page de statistiques HAProxy"]
maj: 2026-12
---

## Symptômes

HAProxy renvoie `503 Service Unavailable – No server is available to handle this request`.

## Diagnostic

1. Page de **statistiques** (si activée) ou socket d'administration :

```bash
echo "show servers state" | socat stdio /run/haproxy/admin.sock
echo "show stat" | socat stdio /run/haproxy/admin.sock | cut -d, -f1,2,18,37 | column -s, -t
```

2. Journaux HAProxy (`journalctl -u haproxy`) : raison du passage DOWN (`Layer4 timeout`, `Layer7 wrong status`, `Layer4 connection problem`).
3. Tester la sonde à la main depuis le serveur HAProxy : `curl -I http://10.0.10.21:8080/health`.

## Causes probables

- Serveurs applicatifs arrêtés ou en erreur.
- Sonde de santé inadaptée : chemin qui renvoie 404/301, en-tête `Host` attendu par l'application, HTTPS côté backend.
- Pare-feu entre HAProxy et les backends.

## Résolution

1. Rétablir les backends.
2. Corriger la sonde :

```
backend app
    option httpchk
    http-check send meth GET uri /health ver HTTP/1.1 hdr Host app.entreprise.fr
    http-check expect status 200
    server web1 10.0.10.21:8080 check inter 5s fall 3 rise 2
    server web2 10.0.10.22:8080 check inter 5s fall 3 rise 2
```

3. Valider puis recharger sans coupure : `haproxy -c -f /etc/haproxy/haproxy.cfg && systemctl reload haproxy`.
4. Maintenance d'un serveur : `echo "set server app/web1 state drain" | socat stdio /run/haproxy/admin.sock`.

## Vérification

Serveurs UP dans les statistiques et le site répond.

## Escalader si

Haute disponibilité de HAProxy lui-même (keepalived/VRRP) défaillante : N3 réseau.

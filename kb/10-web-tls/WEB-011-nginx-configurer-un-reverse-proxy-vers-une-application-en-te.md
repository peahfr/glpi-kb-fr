---
id: WEB-011
titre: "Nginx : configurer un reverse proxy vers une application (en-têtes, WebSocket)"
categorie: "Serveurs web et certificats > Nginx"
niveau: N2
faq: false
mots_cles: [Nginx, reverse proxy, proxy_pass, X-Forwarded-For, WebSocket, Upgrade, proxy_set_header]
systemes: [Nginx]
references: ["https://nginx.org/en/docs/http/ngx_http_proxy_module.html", "https://nginx.org/en/docs/http/websocket.html"]
maj: 2026-12
---

## Symptômes

L'application publiée derrière Nginx enregistre l'adresse IP du proxy au lieu de celle des clients, génère des liens en `http://`, ou ses fonctions temps réel (WebSocket) ne marchent pas.

## Diagnostic

L'application ne voit que la connexion venant de Nginx : il faut lui transmettre l'hôte, l'adresse du client et le protocole d'origine, et autoriser la montée en WebSocket.

## Résolution

```nginx
map $http_upgrade $connection_upgrade {
    default upgrade;
    ''      close;
}

server {
    listen 443 ssl;
    server_name app.entreprise.fr;
    # ssl_certificate ... (WEB-001)

    location / {
        proxy_pass http://10.0.40.20:8080;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection $connection_upgrade;
        proxy_read_timeout 120s;
    }
}
```

Configurer ensuite l'application pour qu'elle fasse confiance à ces en-têtes **uniquement** quand ils viennent du proxy (liste des proxys de confiance), sinon un client peut les falsifier.

`nginx -t && systemctl reload nginx`.

## Vérification

L'application affiche les vraies adresses des clients, génère des liens en https, et la console du navigateur ne montre plus d'erreur WebSocket.

## Escalader si

Boucle de redirection : voir WEB-007. Erreur 502 : WEB-003.

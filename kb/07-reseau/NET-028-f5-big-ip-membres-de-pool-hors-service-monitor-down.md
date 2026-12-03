---
id: NET-028
titre: "F5 BIG-IP : membres de pool hors service (monitor down)"
categorie: "Réseau > Équilibrage de charge"
niveau: N3
faq: false
mots_cles: [F5, BIG-IP, pool member down, monitor, health monitor, virtual server, SNAT, tmsh]
systemes: [F5 BIG-IP LTM]
references: ["tmsh show ltm pool", "tmsh show ltm monitor"]
maj: 2026-12
---

## Symptômes

Le serveur virtuel ne répond plus ou partiellement ; membres de pool rouges (*offline*) dans l'interface.

## Diagnostic

```
tmsh show ltm pool app_pool members
tmsh list ltm monitor http mon_app
tail -f /var/log/ltm | grep -i monitor        ! raisons des changements d'état
```

Tester la requête de la sonde depuis le BIG-IP (même adresse source que la sonde : l'adresse self IP) :

```bash
curl -v -H "Host: app.entreprise.fr" http://10.0.10.21:8080/health
```

## Causes probables

- Application en panne sur les membres.
- **Sonde** inadaptée : chaîne d'envoi (`send`) sans en-tête `Host`/HTTP/1.1, chaîne de réception (`recv`) qui ne correspond plus à la réponse, HTTPS sans profil adapté.
- Pare-feu ou routage entre la self IP du BIG-IP et les serveurs.
- Réponses qui ne reviennent pas par le BIG-IP (absence de **SNAT** alors que les serveurs n'ont pas le BIG-IP comme passerelle).

## Résolution

1. Rétablir l'application.
2. Corriger la sonde, par exemple : `send "GET /health HTTP/1.1\r\nHost: app.entreprise.fr\r\nConnection: close\r\n\r\n"` et `recv "200 OK"`.
3. Activer **SNAT Automap** sur le serveur virtuel si le routage retour l'exige.
4. Ouvrir les flux depuis les self IP vers les membres.

## Vérification

Membres verts et serveur virtuel disponible.

## Escalader si

Problème sur la paire haute disponibilité (synchronisation, bascule) : équipe réseau N3 / support F5.

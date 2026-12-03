---
id: MW-002
titre: "Redis : connexion refusée depuis un autre serveur"
categorie: "Middleware, cache et messagerie > Redis"
niveau: N3
faq: false
mots_cles: [Redis connexion refusée, bind, protected-mode, requirepass, ACL Redis, port 6379, DENIED Redis is running in protected mode]
systemes: [Redis 7.x, Valkey]
references: ["redis.conf : bind, protected-mode, requirepass, ACL"]
maj: 2026-12
---

## Symptômes

`Could not connect to Redis at 10.0.20.15:6379: Connection refused`, ou `DENIED Redis is running in protected mode…`, ou `NOAUTH Authentication required`.

## Diagnostic

```bash
ss -tlnp | grep 6379                 # 127.0.0.1:6379 = écoute locale seulement
redis-cli CONFIG GET bind
redis-cli CONFIG GET protected-mode
```

## Résolution

1. Écouter sur l'interface privée (dans `redis.conf`) puis redémarrer :

```
bind 127.0.0.1 10.0.20.15
protected-mode yes
```

2. Activer l'authentification (obligatoire dès que Redis écoute sur le réseau) — de préférence des **ACL** nominatives :

```
user app on >MotDePasseLong ~app:* +@read +@write -@dangerous
user default off
```

   (ou au minimum `requirepass`), et configurer l'application en conséquence.
3. Pare-feu : n'autoriser 6379 que depuis les serveurs applicatifs ; **jamais** exposer Redis sur Internet (cible fréquente d'attaques automatisées).
4. Chiffrement TLS si le réseau n'est pas de confiance (`tls-port`).

## Vérification

`redis-cli -h 10.0.20.15 --user app --pass '…' PING` renvoie `PONG` depuis le serveur applicatif.

## Escalader si

Instance exposée publiquement sans mot de passe découverte : considérer le serveur comme potentiellement compromis (SEC-012).

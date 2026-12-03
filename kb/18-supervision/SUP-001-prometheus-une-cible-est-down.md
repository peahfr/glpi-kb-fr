---
id: SUP-001
titre: "Prometheus : une cible est « DOWN »"
categorie: "Supervision et observabilité > Prometheus"
niveau: N2
faq: false
mots_cles: [Prometheus, target down, up == 0, node_exporter, scrape, context deadline exceeded, connection refused]
systemes: [Prometheus 2.x/3.x, node_exporter]
references: ["Interface Prometheus > Status > Targets"]
maj: 2026-12
---

## Symptômes

Alerte `InstanceDown` ; dans *Status > Targets*, la cible est rouge avec une erreur.

## Diagnostic

1. Lire l'erreur de la cible :
   - `connection refused` → l'exporteur ne tourne pas ou écoute ailleurs ;
   - `context deadline exceeded` → délai dépassé (pare-feu qui jette les paquets, exporteur lent) ;
   - `server returned HTTP status 401/403` → authentification ;
   - `no such host` → DNS.
2. Depuis le serveur Prometheus : `curl -s http://srv-web01:9100/metrics | head`.
3. Sur la cible : `systemctl status prometheus-node-exporter` (nom selon le paquet), `ss -tlnp | grep 9100`.

## Résolution

1. Démarrer/activer l'exporteur : `systemctl enable --now prometheus-node-exporter`.
2. Ouvrir le port depuis le seul serveur Prometheus (LIN-020).
3. Exporteur lent (beaucoup de collecteurs, textfile volumineux) : augmenter `scrape_timeout` pour ce job ou désactiver les collecteurs inutiles.
4. Corriger la cible dans `prometheus.yml` ou la découverte de services, puis recharger : `curl -X POST http://localhost:9090/-/reload` (avec `--web.enable-lifecycle`) ou `systemctl reload prometheus`.

## Vérification

La cible est verte dans *Targets* et `up{instance="srv-web01:9100"}` vaut 1.

## Escalader si

Plusieurs cibles d'un même réseau DOWN simultanément : problème réseau entre Prometheus et ce réseau.

---
id: WEB-001
titre: "Certificat Let's Encrypt expiré ou non renouvelé (certbot)"
categorie: "Serveurs web et certificats > Certificats TLS"
niveau: N2
faq: false
mots_cles: [Let's Encrypt, certbot, certificat expiré, renouvellement, NET::ERR_CERT_DATE_INVALID, challenge HTTP-01, certbot.timer]
systemes: [Debian, Ubuntu, nginx, Apache]
references: ["certbot renew --dry-run", "man certbot"]
maj: 2026-12
---

## Symptômes

Navigateur : « Votre connexion n'est pas privée » / `NET::ERR_CERT_DATE_INVALID` ; e-mails d'expiration non traités.

## Diagnostic

```bash
certbot certificates                       # dates d'expiration
systemctl list-timers | grep certbot       # renouvellement automatique actif ?
certbot renew --dry-run                    # simulation : affiche l'erreur exacte
```

## Causes probables

- Timer/cron de renouvellement absent ou désactivé.
- Challenge **HTTP-01** impossible : port 80 fermé, redirection qui casse `/.well-known/acme-challenge/`, DNS qui pointe ailleurs.
- Serveur web non rechargé après renouvellement (nouveau certificat sur disque, ancien en mémoire).
- Limites de débit Let's Encrypt atteintes après trop d'essais.

## Résolution

1. Corriger la cause indiquée par `--dry-run` (ouvrir le port 80, exclure le chemin ACME de la redirection, corriger le DNS).
2. Renouveler : `certbot renew` (ou `certbot renew --cert-name site.fr --force-renewal` pour un seul certificat).
3. Recharger automatiquement le serveur web après chaque renouvellement :

```bash
echo -e '#!/bin/sh\nsystemctl reload nginx' > /etc/letsencrypt/renewal-hooks/deploy/reload-nginx.sh
chmod +x /etc/letsencrypt/renewal-hooks/deploy/reload-nginx.sh
```

4. Domaine non joignable en HTTP (interne, wildcard) : utiliser le challenge **DNS-01** avec le plugin de votre fournisseur DNS.
5. Superviser l'expiration (SUP-006).

## Vérification

`echo | openssl s_client -connect site.fr:443 -servername site.fr 2>/dev/null | openssl x509 -noout -dates` montre la nouvelle date.

## Escalader si

Limite de débit atteinte : attendre la fin de la fenêtre et tester sur l'environnement *staging* (`--staging`).

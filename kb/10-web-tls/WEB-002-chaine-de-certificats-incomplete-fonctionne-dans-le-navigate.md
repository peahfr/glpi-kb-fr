---
id: WEB-002
titre: "Chaîne de certificats incomplète (fonctionne dans le navigateur, pas dans curl ou sur mobile)"
categorie: "Serveurs web et certificats > Certificats TLS"
niveau: N2
faq: false
mots_cles: [chaîne de certificats, certificat intermédiaire, unable to verify the first certificate, fullchain, SSL Labs, curl erreur 60]
systemes: [nginx, Apache, IIS, HAProxy]
references: ["openssl s_client -showcerts"]
maj: 2026-12
---

## Symptômes

Le site s'affiche dans certains navigateurs, mais `curl` renvoie `SSL certificate problem: unable to get local issuer certificate`, une application Java/Android refuse la connexion, ou une API cliente échoue (« unable to verify the first certificate »).

## Diagnostic

```bash
openssl s_client -connect site.fr:443 -servername site.fr -showcerts </dev/null 2>/dev/null | grep -E "^ [0-9] s:|i:"
```

Le serveur doit envoyer le certificat du site **et** le(s) certificat(s) intermédiaire(s). Une seule entrée `0 s:` = chaîne incomplète. (Les navigateurs compensent parfois en téléchargeant l'intermédiaire, pas les autres clients.)

## Résolution

- **nginx** : `ssl_certificate` doit pointer vers le fichier **fullchain** (certificat + intermédiaires) :

```
ssl_certificate     /etc/ssl/site/fullchain.pem;
ssl_certificate_key /etc/ssl/site/privkey.pem;
```

  Construire le fichier si besoin : `cat site.crt intermediaire.crt > fullchain.pem` (le certificat du site en premier ; ne pas inclure la racine).
- **Apache ≥ 2.4.8** : `SSLCertificateFile` avec le fullchain.
- **IIS** : importer le certificat intermédiaire dans le magasin *Autorités de certification intermédiaires* de l'ordinateur.

Recharger le service.

## Vérification

`curl -v https://site.fr` réussit sans `-k`, et la commande `openssl s_client` liste au moins deux certificats.

## Escalader si

Certificat d'une AC interne : le déployer dans le magasin de confiance des clients (GPO, Intune, `update-ca-certificates`).

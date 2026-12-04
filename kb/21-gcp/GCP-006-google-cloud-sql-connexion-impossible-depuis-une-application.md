---
id: GCP-006
titre: "Google Cloud SQL : connexion impossible depuis une application"
categorie: "Google Cloud > Bases de données GCP"
niveau: N2
faq: false
mots_cles: [Cloud SQL, connexion impossible, réseaux autorisés, Cloud SQL Auth Proxy, IP privée, cloudsql.client]
systemes: [Google Cloud SQL, GKE, Compute Engine, Cloud Run]
references: ["https://cloud.google.com/sql/docs/mysql/connect-overview"]
maj: 2026-12
---

## Symptômes

L'application ne se connecte pas à l'instance Cloud SQL (*timeout* ou refus).

## Diagnostic

1. Type de connectivité de l'instance : **IP publique** (avec réseaux autorisés) et/ou **IP privée** (accès aux services privés dans le VPC).
2. Méthode de connexion : directe par IP, ou via le **Cloud SQL Auth Proxy** / les connecteurs de langage (recommandé : chiffrement et autorisation IAM).
3. Rôle IAM `roles/cloudsql.client` pour le compte de service de l'application (nécessaire avec le proxy).

## Causes probables

- IP publique sans l'adresse du client dans les réseaux autorisés.
- IP privée alors que le client est hors du VPC (ou dans un VPC non appairé).
- Compte de service sans le rôle `cloudsql.client`.
- SSL exigé par l'instance mais non utilisé par le client.

## Résolution

1. Préférer l'IP privée pour les ressources dans le VPC, ou le Cloud SQL Auth Proxy :

```bash
./cloud-sql-proxy --port 5432 <projet>:<région>:<instance>
```

2. Attribuer `roles/cloudsql.client` au compte de service.
3. Éviter d'ajouter `0.0.0.0/0` aux réseaux autorisés.
4. Cloud Run : déclarer la connexion Cloud SQL dans le service.

## Vérification

`psql "host=127.0.0.1 port=5432 user=app dbname=app"` (via le proxy) se connecte.

## Escalader si

Connexions qui saturent l'instance : dimensionner le pool de connexions applicatif.

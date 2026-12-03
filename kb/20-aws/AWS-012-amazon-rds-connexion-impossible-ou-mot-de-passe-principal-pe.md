---
id: AWS-012
titre: "Amazon RDS : connexion impossible ou mot de passe principal perdu"
categorie: "Amazon Web Services > RDS"
niveau: N2
faq: false
mots_cles: [RDS, connexion refusée, timeout RDS, groupe de sécurité RDS, publicly accessible, mot de passe master, modify-db-instance, Secrets Manager]
systemes: [Amazon RDS (MySQL, MariaDB, PostgreSQL), Aurora]
references: ["aws rds modify-db-instance --master-user-password", "aws rds describe-db-instances"]
maj: 2026-12
---

## Symptômes

Timeout ou refus de connexion à une instance RDS ; `password authentication failed` ; mot de passe principal inconnu.

## Diagnostic

1. Point de terminaison et port : `aws rds describe-db-instances --db-instance-identifier db-app --query "DBInstances[].{hote:Endpoint.Address,port:Endpoint.Port,public:PubliclyAccessible}"`.
2. **Groupe de sécurité** de l'instance : autorise-t-il le port depuis le groupe de sécurité de l'application (ou l'IP du poste via VPN) ?
3. Client dans le même VPC (ou connecté par VPN/peering) ? Une instance non publique n'est pas joignable depuis Internet, par conception.
4. TLS exigé par le groupe de paramètres (`rds.force_ssl` / `require_secure_transport`) ?

## Résolution

1. Autoriser le flux : règle entrante sur le port (3306/5432) avec le **groupe de sécurité source** de l'application.
2. Accès administrateur depuis un poste : passer par un bastion/Session Manager avec redirection de port plutôt que rendre l'instance publique :

```bash
aws ssm start-session --target i-bastion --document-name AWS-StartPortForwardingSessionToRemoteHost \
  --parameters '{"host":["db-app.xxxx.eu-west-3.rds.amazonaws.com"],"portNumber":["5432"],"localPortNumber":["5432"]}'
```

3. Mot de passe principal perdu :

```bash
aws rds modify-db-instance --db-instance-identifier db-app --master-user-password '<Nouveau>' --apply-immediately
```

   Mieux : gestion du mot de passe principal par **Secrets Manager** (`--manage-master-user-password`), avec rotation.

## Vérification

Connexion réussie depuis l'application et depuis le poste via le tunnel.

## Escalader si

Problèmes de performance (connexions saturées, CPU) : Performance Insights, BDD-002/BDD-003.

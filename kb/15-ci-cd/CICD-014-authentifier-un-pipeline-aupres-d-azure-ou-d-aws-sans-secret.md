---
id: CICD-014
titre: "Authentifier un pipeline auprès d'Azure ou d'AWS sans secret (OIDC)"
categorie: "CI/CD > Sécurité"
niveau: N3
faq: false
mots_cles: [OIDC, fédération d'identité, workload identity federation, AssumeRoleWithWebIdentity, id-token write, azure/login, aws-actions/configure-aws-credentials]
systemes: [GitHub Actions, GitLab CI, Microsoft Entra ID, AWS IAM]
references: ["azure/login", "aws-actions/configure-aws-credentials"]
maj: 2026-12
---

## Symptômes

Les pipelines utilisent des clés d'accès cloud longue durée stockées en secret (risque de fuite, rotation oubliée), ou l'authentification OIDC échoue (`AADSTS70021: No matching federated identity record found`, `Not authorized to perform sts:AssumeRoleWithWebIdentity`).

## Diagnostic

La CI obtient un jeton OIDC signé décrivant le dépôt, la branche ou l'environnement (*subject*). Le fournisseur cloud l'échange contre des identifiants temporaires **si le sujet correspond exactement** à la configuration de confiance.

## Résolution

**Azure** — application Entra (ou identité managée) avec un *identifiant fédéré* dont le sujet est par exemple `repo:org/depot:environment:production`, rôle RBAC minimal sur le groupe de ressources :

```yaml
permissions: { id-token: write, contents: read }
steps:
  - uses: azure/login@v2
    with:
      client-id: ${{ vars.AZURE_CLIENT_ID }}
      tenant-id: ${{ vars.AZURE_TENANT_ID }}
      subscription-id: ${{ vars.AZURE_SUBSCRIPTION_ID }}
```

**AWS** — fournisseur d'identité OIDC `token.actions.githubusercontent.com` dans IAM, rôle dont la politique de confiance restreint `token.actions.githubusercontent.com:sub` (ex. `repo:org/depot:ref:refs/heads/main`) et `aud` = `sts.amazonaws.com` :

```yaml
  - uses: aws-actions/configure-aws-credentials@v4
    with:
      role-to-assume: arn:aws:iam::123456789012:role/gha-deploy
      aws-region: eu-west-3
```

Erreur de correspondance : comparer le sujet réellement émis (il diffère pour une PR, un tag, un environnement) avec celui configuré. GitLab : `id_tokens:` avec `aud` adapté.

## Vérification

Le job s'authentifie sans aucun secret cloud ; les anciennes clés peuvent être supprimées.

## Escalader si

Besoin de droits larges (abonnement entier, administrateur) : découper par environnement et faire valider.

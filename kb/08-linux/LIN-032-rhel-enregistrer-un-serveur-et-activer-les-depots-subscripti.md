---
id: LIN-032
titre: "RHEL : enregistrer un serveur et activer les dépôts (subscription-manager)"
categorie: "Linux > RHEL et dérivés"
niveau: N2
faq: false
mots_cles: [RHEL, subscription-manager, enregistrement, activation key, This system is not registered, dépôts]
systemes: [RHEL 8 / 9 / 10]
references: ["https://docs.redhat.com/en/documentation/subscription_central/"]
maj: 2026-12
---

## Symptômes

`dnf` affiche « This system is not registered with an entitlement server » et n'a aucun dépôt Red Hat.

## Diagnostic

```bash
subscription-manager status
subscription-manager identity
subscription-manager repos --list-enabled
```

## Résolution

1. Enregistrer avec une **clé d'activation** (préférable à un compte personnel dans les scripts) :

```bash
subscription-manager register --org <ID organisation> --activationkey <clé>
```

2. Avec le mode *Simple Content Access* (par défaut sur les comptes récents), aucune attache d'abonnement n'est nécessaire après l'enregistrement.
3. Activer un dépôt supplémentaire si besoin :

```bash
subscription-manager repos --enable codeready-builder-for-rhel-9-x86_64-rpms
```

4. Serveur cloné : `subscription-manager clean` puis réenregistrer (sinon deux serveurs partagent la même identité).
5. Derrière un proxy : `subscription-manager config --server.proxy_hostname=proxy --server.proxy_port=3128`.

## Vérification

`subscription-manager status` est correct et `dnf repolist` affiche les dépôts BaseOS et AppStream.

## Escalader si

Plus d'abonnements disponibles : vérifier le nombre de systèmes enregistrés sur le portail Red Hat et retirer les serveurs supprimés.

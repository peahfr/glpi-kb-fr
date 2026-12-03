---
id: CICD-018
titre: "Artifactory / Nexus : dépendances introuvables ou erreur 401 dans les builds"
categorie: "CI/CD > Gestion des artefacts"
niveau: N3
faq: false
mots_cles: [Artifactory, Nexus, 401 Unauthorized, dépôt virtuel, remote repository, npmrc, settings.xml, pip.conf, proxy de dépendances]
systemes: [JFrog Artifactory, Sonatype Nexus]
references: ["Configuration des clients : .npmrc, settings.xml, pip.conf"]
maj: 2026-12
---

## Symptômes

Builds en échec : `401 Unauthorized`, `404 Not Found` sur une dépendance publique, ou téléchargements très lents.

## Diagnostic

1. Le client pointe-t-il vers le **dépôt virtuel** (qui agrège dépôts locaux et distants) et non vers un dépôt local seul ?
2. Identifiants : jeton expiré, utilisateur sans droit de lecture sur le dépôt, variable de CI absente.
3. Dépôt **distant** (proxy de npmjs, Maven Central, PyPI) : la plateforme sort-elle sur Internet (proxy d'entreprise) ? Le dépôt distant est-il en mode hors ligne ?
4. Tester directement : `curl -u user:jeton -I https://artifactory.entreprise.local/artifactory/api/npm/npm-virtuel/express`.

## Résolution

1. Configurer le client vers le dépôt virtuel, avec un jeton :
   - npm : `.npmrc` → `registry=https://…/api/npm/npm-virtuel/` + `//…/:_authToken=${NPM_TOKEN}` ;
   - Maven : `settings.xml` avec un `mirror` vers le dépôt virtuel et un `server` pour les identifiants ;
   - pip : `pip.conf` → `index-url = https://user:${TOKEN}@…/api/pypi/pypi-virtuel/simple`.
2. Renouveler le jeton (jetons d'accès à durée limitée, compte de service CI dédié).
3. Corriger le proxy sortant de la plateforme pour les dépôts distants.
4. Bénéfices à rappeler : cache des dépendances (builds plus rapides, résistance aux pannes des registres publics), contrôle de ce qui entre (analyse des vulnérabilités, Xray/IQ).

## Vérification

Le build télécharge ses dépendances depuis le dépôt virtuel sans erreur.

## Escalader si

Dépendance bloquée par une politique de sécurité (vulnérabilité, licence) : demande d'exception ou version alternative.

---
id: AZ-021
titre: "Azure Arc : un serveur local apparaît déconnecté"
categorie: "Microsoft Azure > Hybride"
niveau: N2
faq: false
mots_cles: [Azure Arc, azcmagent, déconnecté, himds, serveur hybride, agent Connected Machine]
systemes: [Azure Arc-enabled servers, Windows Server, Linux]
references: ["https://learn.microsoft.com/azure/azure-arc/servers/troubleshoot-agent-onboard"]
maj: 2026-12
---

## Symptômes

Dans le portail Azure, un serveur local géré par Azure Arc est à l'état *Déconnecté* ; les extensions (supervision, mises à jour, Defender) ne fonctionnent plus.

## Diagnostic

Sur le serveur :

```text
azcmagent show
azcmagent check
```

- `show` : état de l'agent, dernière communication, identifiants de ressource.
- `check` : test des points de terminaison Azure requis (proxy, pare-feu, DNS).
- Service de l'agent : *Azure Hybrid Instance Metadata Service* (`himds`).

## Causes probables

- Flux HTTPS sortant bloqué vers les points de terminaison Azure Arc (pare-feu, proxy modifié).
- Service de l'agent arrêté.
- Serveur cloné avec la même identité Arc.
- Déconnexion de longue durée qui fait expirer les identifiants de l'agent (le serveur doit alors être réintégré).

## Résolution

1. Rétablir l'accès aux points de terminaison listés par `azcmagent check` ; configurer le proxy : `azcmagent config set proxy.url http://proxy:3128`.
2. Redémarrer le service de l'agent.
3. Serveur cloné ou identifiants expirés : `azcmagent disconnect` puis `azcmagent connect` avec les paramètres d'intégration.

## Vérification

`azcmagent show` indique `Connected` et l'état est mis à jour dans le portail.

## Escalader si

Nombreux serveurs déconnectés en même temps : changement réseau ou proxy global à identifier.

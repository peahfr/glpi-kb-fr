---
id: CICD-016
titre: "Jenkins : agent hors ligne ou builds bloqués dans la file d'attente"
categorie: "CI/CD > Jenkins"
niveau: N3
faq: false
mots_cles: [Jenkins, agent offline, file d'attente, Waiting for next available executor, label, JNLP, inbound agent, disque plein Jenkins]
systemes: [Jenkins LTS]
references: ["Manage Jenkins > Nodes", "Journal de l'agent"]
maj: 2026-12
---

## Symptômes

Builds bloqués : « Waiting for next available executor on 'linux-docker' » ; agent affiché hors ligne (croix rouge).

## Diagnostic

1. *Manage Jenkins > Nodes* : état de l'agent et raison de la déconnexion (espace disque, temps de réponse, déconnexion du canal).
2. Le **label** demandé par le pipeline (`agent { label 'linux-docker' }`) correspond-il à au moins un agent en ligne ?
3. Agent entrant (*inbound*, ex-JNLP) : le port TCP des agents ou WebSocket est-il joignable depuis l'agent ? Journal de l'agent côté machine.
4. Contrôleur : disque de `JENKINS_HOME` plein, mémoire saturée ?

## Résolution

1. Libérer de l'espace (anciens builds, workspaces : *Discard old builds* dans les jobs, nettoyage des workspaces).
2. Relancer l'agent (service, ou relance automatique par le plugin cloud Kubernetes/Docker/EC2).
3. Corriger les labels ou ajouter des agents / exécuteurs.
4. Ne pas exécuter de builds sur le contrôleur (0 exécuteur sur le nœud intégré) pour des raisons de sécurité et de stabilité.
5. Mettre à jour Jenkins et les plugins régulièrement (avis de sécurité fréquents), en testant d'abord.

## Vérification

Agent en ligne et file d'attente qui se vide.

## Escalader si

Contrôleur instable (mémoire, plugins incompatibles) : sauvegarde de `JENKINS_HOME` et intervention planifiée.

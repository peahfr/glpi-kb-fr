---
id: CICD-001
titre: "GitHub Actions : runner auto-hébergé hors ligne, jobs en attente"
categorie: "CI/CD > GitHub Actions"
niveau: N3
faq: false
mots_cles: [GitHub Actions, self-hosted runner, offline, Waiting for a runner, runs-on, labels, actions-runner]
systemes: [GitHub Actions, Linux, Windows]
references: ["Documentation GitHub : self-hosted runners"]
maj: 2026-12
---

## Symptômes

Jobs bloqués sur « Waiting for a runner to pick up this job… » ; le runner apparaît *Offline* dans *Settings > Actions > Runners*.

## Diagnostic

1. Les **labels** demandés par `runs-on` correspondent-ils exactement à ceux du runner (ex. `[self-hosted, linux, x64, build]`) ?
2. Sur la machine du runner :

```bash
cd /opt/actions-runner
sudo ./svc.sh status
journalctl -u 'actions.runner.*' -n 50
ls _diag/ && tail -50 _diag/Runner_*.log
```

3. Le runner sort-il vers `github.com` et `*.actions.githubusercontent.com` en HTTPS (proxy, pare-feu) ?
4. Le runner est-il dans le bon **groupe de runners** autorisé pour ce dépôt ?

## Causes probables

- Service arrêté (redémarrage de la machine sans service installé).
- Version du runner trop ancienne (GitHub impose des mises à jour ; un runner trop vieux est refusé).
- Proxy non configuré, disque plein (`_work`).
- Labels ou groupe incorrects.

## Résolution

1. Installer/relancer en service : `sudo ./svc.sh install && sudo ./svc.sh start`.
2. Mettre à jour le runner (mise à jour automatique activée par défaut ; sinon télécharger la dernière version).
3. Proxy : variables `https_proxy`/`no_proxy` dans le fichier `.env` du runner.
4. Nettoyer `_work` ; préférer des runners **éphémères** (`--ephemeral`) ou Actions Runner Controller sur Kubernetes pour repartir d'un environnement propre à chaque job.

## Vérification

Le runner apparaît *Idle* puis prend le job.

## Escalader si

Dépôt public avec runner auto-hébergé : risque d'exécution de code non fiable (PR de forks) ; à interdire.

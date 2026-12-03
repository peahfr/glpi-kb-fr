---
id: CICD-009
titre: "Déploiement par SSH depuis un pipeline qui échoue (clé, host key)"
categorie: "CI/CD > Déploiement"
niveau: N3
faq: false
mots_cles: [déploiement SSH CI, Host key verification failed, ssh-agent, known_hosts CI, clé de déploiement, rsync]
systemes: [GitHub Actions, GitLab CI, Linux]
references: ["ssh-keyscan", "ssh-agent"]
maj: 2026-12
---

## Symptômes

Étape de déploiement en échec : `Host key verification failed`, `Permission denied (publickey)`, ou blocage sur une question interactive.

## Diagnostic

1. La clé privée est-elle fournie au job (variable de type fichier ou secret) avec un format intact (fin de ligne finale) ?
2. L'empreinte du serveur est-elle connue (`known_hosts`) ?
3. Le serveur est-il joignable depuis le runner (runner hébergé = IP publique variable, souvent bloquée par le pare-feu) ?

## Résolution

```yaml
# GitLab CI (extrait)
deploy:
  before_script:
    - eval "$(ssh-agent -s)"
    - chmod 600 "$SSH_PRIVATE_KEY" && ssh-add "$SSH_PRIVATE_KEY"     # variable de type Fichier
    - mkdir -p ~/.ssh && echo "$SSH_KNOWN_HOSTS" > ~/.ssh/known_hosts   # empreinte stockée en variable
  script:
    - rsync -az --delete dist/ deploy@srv-web:/var/www/site/
    - ssh deploy@srv-web 'sudo systemctl reload nginx'
```

- Générer `SSH_KNOWN_HOSTS` une fois avec `ssh-keyscan srv-web` **et vérifier l'empreinte** ; ne pas désactiver `StrictHostKeyChecking`.
- Utiliser une **clé dédiée au déploiement**, sur un compte `deploy` aux droits limités (sudo restreint à la commande nécessaire, LIN-027).
- Serveur non exposé : runner auto-hébergé dans le réseau, ou approche « pull » (GitOps, agent sur le serveur).

## Vérification

Le déploiement s'exécute sans interaction et l'application est mise à jour.

## Escalader si

Ouverture de SSH vers Internet demandée pour la CI : préférer un runner interne ou un bastion.

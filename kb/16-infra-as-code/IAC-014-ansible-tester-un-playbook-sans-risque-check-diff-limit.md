---
id: IAC-014
titre: "Ansible : tester un playbook sans risque (check, diff, limit)"
categorie: "Infrastructure as Code > Ansible"
niveau: N2
faq: false
mots_cles: [Ansible, check mode, diff, limit, tags, serial, dry run, playbook]
systemes: [Ansible]
references: ["https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_checkmode.html"]
maj: 2026-12
---

## Symptômes

On s'apprête à lancer un playbook sur la production et on veut d'abord savoir ce qu'il va changer, ou ne l'appliquer qu'à une partie des serveurs.

## Diagnostic

Ansible propose plusieurs options de sécurité, cumulables.

## Résolution

1. **Simuler** et voir les différences de fichiers :

```bash
ansible-playbook site.yml --check --diff
```

(Certains modules, comme `command` ou `shell`, ne savent pas simuler : ils sont sautés ou doivent être protégés par `check_mode` / `when`.)

2. **Limiter** à un serveur ou un groupe : `--limit web01` ou `--limit 'web:!web03'`.
3. **Cibler** une partie du playbook : `--tags nginx` (et `--list-tasks` pour vérifier).
4. **Avancer par lots** en production : dans le playbook, `serial: 1` ou `serial: "20%"`, avec `max_fail_percentage` pour s'arrêter en cas de problème.
5. Lister les hôtes touchés sans rien exécuter : `--list-hosts`.

## Vérification

La simulation ne montre que les changements attendus, puis l'exécution réelle sur un premier serveur confirme le comportement.

## Escalader si

Le playbook affiche `changed` à chaque exécution : corriger son idempotence (IAC-007) avant de l'utiliser en production.

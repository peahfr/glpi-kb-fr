---
id: IAC-007
titre: "Ansible : une tâche indique « changed » à chaque exécution (non idempotente)"
categorie: "Infrastructure as Code > Ansible"
niveau: N3
faq: false
mots_cles: [idempotence, changed, command, shell, creates, changed_when, check mode, diff]
systemes: [Ansible 2.15+ / ansible-core]
references: ["ansible-playbook --check --diff"]
maj: 2026-12
---

## Symptômes

Chaque exécution du playbook signale des tâches `changed` alors que rien n'a changé ; les gestionnaires (*handlers*) redémarrent des services inutilement.

## Diagnostic

```bash
ansible-playbook site.yml --check --diff     # quelles tâches changent et pourquoi
```

Coupables fréquents : `command`/`shell` (toujours `changed` par défaut), modèles contenant une date ou un ordre non déterministe, `lineinfile` avec une expression régulière qui ne correspond pas à la ligne qu'il ajoute.

## Résolution

1. Utiliser le **module dédié** plutôt que `shell` (`apt`, `systemd`, `user`, `file`, `copy`, `template`, `community.general.*`).
2. Si `command`/`shell` est inévitable :

```yaml
- name: Initialiser la base
  ansible.builtin.command: /opt/app/bin/init-db
  args:
    creates: /opt/app/.db_initialisee        # ne s'exécute pas si le fichier existe

- name: Lire la version
  ansible.builtin.command: /opt/app/bin/app --version
  register: version
  changed_when: false                        # lecture seule
```

3. Modèles : retirer les valeurs variables (dates, `ansible_date_time`), trier les listes.
4. `lineinfile` : une `regexp` qui correspond aussi à la ligne finale.
5. Tester l'idempotence en CI (Molecule : deuxième exécution sans `changed`).

## Vérification

Une deuxième exécution consécutive affiche `changed=0`.

## Escalader si

Rôle tiers non idempotent : contribuer un correctif ou le remplacer.

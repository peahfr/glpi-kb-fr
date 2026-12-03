---
id: IAC-005
titre: "Ansible : hôte « UNREACHABLE »"
categorie: "Infrastructure as Code > Ansible"
niveau: N3
faq: false
mots_cles: [Ansible, UNREACHABLE, Failed to connect to the host via ssh, inventaire, ansible -m ping, WinRM, ssh_args]
systemes: [Ansible 2.15+ / ansible-core]
references: ["ansible -m ping", "ansible-inventory --graph"]
maj: 2026-12
---

## Symptômes

`fatal: [srv-web01]: UNREACHABLE! => {"msg": "Failed to connect to the host via ssh: …"}`.

## Diagnostic

```bash
ansible-inventory -i inventaire.yml --host srv-web01      # variables effectives (ansible_host, ansible_user…)
ansible srv-web01 -i inventaire.yml -m ping -vvvv           # détail de la commande SSH
ssh -i ~/.ssh/cle_ansible ansible@srv-web01                  # même connexion à la main
```

## Causes probables

- Nom non résolu ou `ansible_host` erroné.
- Mauvais utilisateur ou mauvaise clé (`ansible_user`, `ansible_ssh_private_key_file`).
- Empreinte inconnue ou changée (LIN-013).
- Pare-feu, bastion nécessaire.
- Hôtes Windows : connexion WinRM ou SSH non configurée (`ansible_connection: winrm` / `ssh`).

## Résolution

1. Corriger l'inventaire :

```yaml
web:
  hosts:
    srv-web01:
      ansible_host: 10.0.10.21
  vars:
    ansible_user: ansible
    ansible_ssh_private_key_file: ~/.ssh/cle_ansible
```

2. Passage par un bastion : `ansible_ssh_common_args: '-o ProxyJump=bastion.entreprise.fr'`.
3. Première connexion à de nouveaux hôtes : peupler `known_hosts` après vérification plutôt que désactiver `host_key_checking`.
4. Windows : configurer WinRM (HTTPS) ou OpenSSH, et le paramètre de connexion correspondant.

## Vérification

`ansible srv-web01 -m ping` renvoie `"ping": "pong"`.

## Escalader si

Plusieurs hôtes injoignables d'un coup : réseau ou bastion en panne.

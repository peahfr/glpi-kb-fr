---
id: IAC-013
titre: "Ansible : la connexion aux serveurs Windows échoue (WinRM)"
categorie: "Infrastructure as Code > Ansible"
niveau: N2
faq: false
mots_cles: [Ansible, Windows, WinRM, pywinrm, win_ping, Kerberos, NTLM, 5986]
systemes: [Ansible, Windows Server]
references: ["https://docs.ansible.com/ansible/latest/os_guide/windows_winrm.html"]
maj: 2026-12
---

## Symptômes

`ansible srv-win01 -m ansible.windows.win_ping` échoue (« ntlm: auth method ntlm requires a password », « certificate verify failed », *timeout*).

## Diagnostic

1. WinRM fonctionne-t-il hors Ansible ? `Test-WSMan srv-win01` depuis un poste Windows (ADS-026).
2. Bibliothèque Python `pywinrm` installée sur le nœud de contrôle (et `pywinrm[kerberos]` pour Kerberos).
3. Variables de connexion de l'inventaire.

## Résolution

Exemple de variables pour un groupe Windows, en HTTPS et Kerberos :

```yaml
ansible_connection: winrm
ansible_port: 5986
ansible_winrm_transport: kerberos
ansible_winrm_server_cert_validation: validate
```

- Kerberos : le nœud de contrôle doit résoudre et joindre le domaine, et utiliser le nom complet des serveurs.
- NTLM (plus simple, moins robuste) : `ansible_winrm_transport: ntlm`, avec `ansible_user` et `ansible_password` stockés dans Ansible Vault (IAC-008).
- Certificat interne : laisser la validation active et faire confiance à l'autorité interne (LIN-040) plutôt que `ignore`.
- Alternative récente : OpenSSH sur Windows avec `ansible_connection: ssh` et `ansible_shell_type: powershell`.

## Vérification

`win_ping` renvoie `pong`.

## Escalader si

Double saut nécessaire (accès à un partage depuis le serveur) : utiliser CredSSP ou la délégation Kerberos, avec validation sécurité.

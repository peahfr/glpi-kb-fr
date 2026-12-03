---
id: SEC-007
titre: "Attaques par force brute SSH : bloquer avec fail2ban"
categorie: "Sécurité et réponse à incident > Serveurs"
niveau: N2
faq: false
mots_cles: [force brute SSH, fail2ban, Failed password, jail sshd, bannissement IP, AbuseIPDB, auth.log]
systemes: [Debian, Ubuntu, RHEL]
references: ["man jail.conf", "fail2ban-client status sshd"]
maj: 2026-12
---

## Symptômes

Journaux pleins de `Failed password for invalid user admin from 203.0.113.45` ; charge inutile sur un serveur exposé.

## Diagnostic

```bash
journalctl -u ssh --since today | grep -c "Failed password"      # "sshd" sur RHEL
grep "Failed password" /var/log/auth.log | awk '{print $(NF-3)}' | sort | uniq -c | sort -rn | head
```

## Résolution

1. **D'abord réduire l'exposition** : SSH accessible seulement via VPN/bastion ou depuis des IP autorisées (pare-feu), authentification par clé uniquement (SEC-014). C'est plus efficace que tout bannissement.
2. Installer et configurer fail2ban :

```bash
apt install fail2ban
cat > /etc/fail2ban/jail.d/sshd.local <<'EOF'
[sshd]
enabled  = true
backend  = systemd
maxretry = 5
findtime = 10m
bantime  = 1h
bantime.increment = true
ignoreip = 127.0.0.1/8 10.0.0.0/8
EOF
systemctl enable --now fail2ban
fail2ban-client status sshd
```

3. Optionnel : signaler automatiquement les IP bannies à une base communautaire (action AbuseIPDB de fail2ban).
4. Débannir une IP légitime : `fail2ban-client set sshd unbanip 198.51.100.7`.

## Vérification

`fail2ban-client status sshd` montre des IP bannies et le volume d'échecs dans les journaux diminue.

## Escalader si

Connexion **réussie** depuis une IP inconnue dans les journaux : compromission possible (SEC-012).

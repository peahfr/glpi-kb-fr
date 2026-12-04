---
id: LIN-041
titre: "Configurer un proxy sortant pour apt, dnf, curl et les services"
categorie: "Linux > Réseau Linux"
niveau: N2
faq: false
mots_cles: [proxy, http_proxy, https_proxy, no_proxy, apt, dnf, Docker, systemd]
systemes: [Debian, Ubuntu, RHEL, Rocky Linux]
references: ["https://manpages.debian.org/apt.conf"]
maj: 2026-12
---

## Symptômes

Le serveur n'a pas d'accès direct à Internet : `apt update`, `dnf`, `curl` ou le téléchargement d'images Docker échouent par expiration du délai.

## Diagnostic

Vérifier l'adresse et le port du proxy d'entreprise, la nécessité d'une authentification, et que le serveur a le droit de l'utiliser.

## Résolution

1. **apt** : `/etc/apt/apt.conf.d/95proxy`

```text
Acquire::http::Proxy "http://proxy.entreprise.local:3128";
Acquire::https::Proxy "http://proxy.entreprise.local:3128";
```

2. **dnf** : dans `/etc/dnf/dnf.conf`, `proxy=http://proxy.entreprise.local:3128`.
3. **Shells et outils** : dans `/etc/environment` :

```text
http_proxy=http://proxy.entreprise.local:3128
https_proxy=http://proxy.entreprise.local:3128
no_proxy=localhost,127.0.0.1,.entreprise.local,10.0.0.0/8
```

4. **Services systemd** (Docker, agents) : ils ne lisent pas `/etc/environment` ; créer une surcharge `systemctl edit docker` avec `Environment="HTTPS_PROXY=http://proxy.entreprise.local:3128" "NO_PROXY=..."`, puis redémarrer le service.
5. Toujours renseigner `no_proxy` pour les adresses internes.

## Vérification

`apt update` ou `dnf makecache` fonctionne, et `curl -I https://example.com` passe par le proxy.

## Escalader si

Proxy avec inspection SSL : ajouter son autorité de certification (LIN-040).

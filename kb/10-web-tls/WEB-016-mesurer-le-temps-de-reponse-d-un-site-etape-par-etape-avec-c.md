---
id: WEB-016
titre: "Mesurer le temps de réponse d'un site étape par étape avec curl"
categorie: "Serveurs web et certificats > Applications web"
niveau: N2
faq: false
mots_cles: [curl, temps de réponse, TTFB, DNS lent, TLS, performance web, lenteur site]
systemes: [Linux, Windows, macOS]
references: ["https://curl.se/docs/manpage.html"]
maj: 2026-12
---

## Symptômes

Un site ou une API est « lent », sans savoir si le problème vient du DNS, du réseau, du TLS ou de l'application.

## Diagnostic

```bash
curl -o /dev/null -s -w 'dns: %{time_namelookup}s\nconnexion: %{time_connect}s\ntls: %{time_appconnect}s\npremier octet: %{time_starttransfer}s\ntotal: %{time_total}s\ncode: %{http_code}\n' https://app.entreprise.fr/
```

(Sous Windows, remplacer `/dev/null` par `NUL`.)

Lecture (temps cumulés depuis le début) :
- **dns** élevé (> 0,2 s) : résolution DNS lente (NET-007) ;
- **connexion** − dns élevé : latence réseau ou port filtré qui finit par répondre ;
- **tls** − connexion élevé : négociation TLS lente (vérification de révocation, chaîne incomplète) ;
- **premier octet** − tls élevé : **l'application** met du temps à répondre (base de données, code) ;
- **total** − premier octet élevé : réponse volumineuse ou débit faible.

## Résolution

Orienter le diagnostic vers la couche en cause : DNS, réseau (NET-018), TLS (WEB-009), ou application (BDD-003, WEB-008, MW-006). Répéter la mesure plusieurs fois et depuis plusieurs endroits (interne, externe) pour comparer.

## Vérification

Après correction, la même commande montre une baisse sur l'étape incriminée.

## Escalader si

Le temps « premier octet » est élevé côté serveur : profilage applicatif par l'équipe de développement.

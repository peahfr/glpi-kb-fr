---
id: ENTRA-008
titre: "Configurer SPF, DKIM et DMARC pour éviter que vos mails partent en spam"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Exchange Online"
niveau: N2
faq: false
mots_cles: [SPF, DKIM, DMARC, spam sortant, délivrabilité, enregistrement TXT, include:spf.protection.outlook.com, Gmail exigences]
systemes: [Exchange Online, DNS]
references: ["RFC 7208 (SPF)", "RFC 6376 (DKIM)", "RFC 7489 (DMARC)"]
maj: 2026-12
---

## Symptômes

Les destinataires externes reçoivent vos e-mails dans leurs indésirables, ou des messages sont rejetés (codes 5.7.x mentionnant SPF/DMARC).

## Diagnostic

```bash
dig +short TXT entreprise.fr                 # SPF
dig +short TXT _dmarc.entreprise.fr          # DMARC
dig +short CNAME selector1._domainkey.entreprise.fr   # DKIM Microsoft 365
```

Envoyer un message vers une boîte Gmail/Outlook.com et afficher l'original : résultats `spf=`, `dkim=`, `dmarc=`.

## Résolution

1. **SPF** — un seul enregistrement TXT, listant tous les services qui envoient pour le domaine (Microsoft 365, outil d'emailing, copieurs…), en restant sous 10 recherches DNS :

```
v=spf1 include:spf.protection.outlook.com include:_spf.outil-emailing.com -all
```

2. **DKIM** — Defender > Stratégies > **Paramètres DKIM** > le domaine : créer les deux CNAME `selector1._domainkey` et `selector2._domainkey` indiqués, puis **Activer**.
3. **DMARC** — commencer en surveillance, puis durcir progressivement :

```
_dmarc.entreprise.fr  TXT  "v=DMARC1; p=none; rua=mailto:dmarc@entreprise.fr"
```

   puis `p=quarantine`, puis `p=reject` une fois les rapports propres.

## Vérification

En-têtes des messages reçus : `spf=pass`, `dkim=pass`, `dmarc=pass`.

## Escalader si

Services tiers inconnus qui envoient au nom du domaine (visibles dans les rapports DMARC) : inventaire avant de passer en `reject`.

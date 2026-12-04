---
id: LIN-031
titre: "RHEL, Rocky, Alma : dnf échoue (dépôt injoignable ou clé GPG)"
categorie: "Linux > RHEL et dérivés"
niveau: N2
faq: false
mots_cles: [dnf, yum, RHEL, Rocky Linux, AlmaLinux, GPG, Failed to download metadata, dépôt]
systemes: [RHEL 8 / 9 / 10, Rocky Linux, AlmaLinux]
references: ["https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/managing_software_with_the_dnf_tool/"]
maj: 2026-12
---

## Symptômes

`dnf update` échoue avec « Failed to download metadata for repo », « Curl error », ou « GPG check FAILED » / « Public key for ... is not installed ».

## Diagnostic

```bash
dnf repolist -v
dnf clean all && dnf makecache
curl -I https://<url du dépôt>
```

- Erreur de téléchargement : DNS, proxy (LIN-041), pare-feu sortant, miroir indisponible, ou dépôt d'une version arrivée en fin de vie.
- Erreur GPG : clé du dépôt non importée ou changée (dépôt tiers, EPEL).

## Résolution

1. Vérifier la résolution DNS et le proxy, puis relancer.
2. Importer la clé fournie par l'éditeur du dépôt (depuis le paquet `*-release` ou l'URL officielle) :

```bash
rpm --import /etc/pki/rpm-gpg/RPM-GPG-KEY-EPEL-9
```

3. Désactiver temporairement un dépôt tiers défaillant : `dnf --disablerepo=<id> update`.
4. RHEL : vérifier l'enregistrement du serveur (LIN-032).
5. Ne pas désactiver `gpgcheck` globalement pour contourner l'erreur.

## Vérification

`dnf makecache` aboutit sans erreur et `dnf check-update` liste les mises à jour.

## Escalader si

La version installée est en fin de vie : plus aucun dépôt ne la sert, planifier la mise à niveau.

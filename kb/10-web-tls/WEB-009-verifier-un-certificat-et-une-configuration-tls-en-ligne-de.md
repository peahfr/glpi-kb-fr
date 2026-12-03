---
id: WEB-009
titre: "Vérifier un certificat et une configuration TLS en ligne de commande"
categorie: "Serveurs web et certificats > Certificats TLS"
niveau: N2
faq: false
mots_cles: [openssl s_client, vérifier certificat, TLS 1.2, TLS 1.3, SAN, date expiration, nmap ssl-enum-ciphers]
systemes: [Linux, Windows (OpenSSL)]
references: ["man openssl-s_client", "man openssl-x509"]
maj: 2026-12
---

## Symptômes

Besoin de vérifier rapidement un certificat (dates, noms couverts, émetteur, protocoles acceptés) sans navigateur.

## Diagnostic

```bash
# Dates, sujet, émetteur
echo | openssl s_client -connect site.fr:443 -servername site.fr 2>/dev/null | openssl x509 -noout -subject -issuer -dates
# Noms couverts (SAN)
echo | openssl s_client -connect site.fr:443 -servername site.fr 2>/dev/null | openssl x509 -noout -ext subjectAltName
# Protocole accepté ?
openssl s_client -connect site.fr:443 -tls1_2 </dev/null
openssl s_client -connect site.fr:443 -tls1_3 </dev/null
# Fichier local
openssl x509 -in cert.pem -noout -text
# La clé correspond-elle au certificat ? (les deux empreintes doivent être identiques)
openssl x509 -noout -pubkey -in cert.pem | openssl sha256
openssl pkey -pubout -in privkey.pem | openssl sha256
# Autres services (SMTP, IMAP)
openssl s_client -connect mail.site.fr:587 -starttls smtp
```

## Résolution

Interpréter : nom absent du SAN → certificat à refaire ; date dépassée → WEB-001 ; clé non correspondante → mauvais couple de fichiers ; TLS 1.0/1.1 acceptés → les désactiver (`ssl_protocols TLSv1.2 TLSv1.3;` dans nginx).

## Vérification

Les commandes renvoient les valeurs attendues ; contrôle complémentaire avec un scanner (testssl.sh, SSL Labs pour les sites publics).

## Escalader si

Exigence de conformité (ANSSI, PCI DSS) : faire valider la configuration TLS par la sécurité.

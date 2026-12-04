---
id: MW-014
titre: "Tomcat : configurer HTTPS avec un certificat (keystore PKCS12)"
categorie: "Middleware, cache et messagerie > Tomcat et Java"
niveau: N2
faq: false
mots_cles: [Tomcat, HTTPS, keystore, PKCS12, server.xml, SSLHostConfig, certificat]
systemes: [Apache Tomcat 10 / 11]
references: ["https://tomcat.apache.org/tomcat-10.1-doc/ssl-howto.html"]
maj: 2026-12
---

## Symptômes

Une application Tomcat doit être servie en HTTPS, ou son certificat doit être renouvelé.

## Diagnostic

1. Option recommandée : **terminer TLS sur un reverse proxy** (Nginx, HAProxy) devant Tomcat (WEB-011), ce qui simplifie le renouvellement.
2. Si TLS doit être sur Tomcat : disposer du certificat, de sa clé et de la chaîne.

## Résolution

1. Créer un magasin PKCS12 :

```bash
openssl pkcs12 -export -in cert.pem -inkey cle.pem -certfile chaine.pem \
  -name tomcat -out /opt/tomcat/conf/tomcat.p12
```

2. Dans `conf/server.xml` :

```xml
<Connector port="8443" protocol="org.apache.coyote.http11.Http11NioProtocol"
           SSLEnabled="true" maxThreads="200">
  <SSLHostConfig protocols="TLSv1.2+TLSv1.3">
    <Certificate certificateKeystoreFile="conf/tomcat.p12"
                 certificateKeystoreType="PKCS12"
                 certificateKeystorePassword="${keystore.password}" />
  </SSLHostConfig>
</Connector>
```

(le mot de passe peut être fourni par une propriété système plutôt qu'en clair).

3. Restreindre les droits du fichier `.p12` au compte de Tomcat, puis redémarrer.

## Vérification

`openssl s_client -connect srv:8443 -servername app.entreprise.fr` affiche la bonne chaîne et la bonne date d'expiration (WEB-009).

## Escalader si

Renouvellements fréquents (certificats courts) : passer par un reverse proxy avec renouvellement automatique (WEB-001).

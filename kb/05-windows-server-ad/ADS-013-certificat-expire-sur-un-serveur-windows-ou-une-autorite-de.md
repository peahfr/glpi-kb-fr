---
id: ADS-013
titre: "Certificat expiré sur un serveur Windows ou une autorité de certification interne"
categorie: "Windows Server et Active Directory > Certificats"
niveau: N2
faq: false
mots_cles: [certificat expiré, ADCS, autorité de certification, certlm.msc, renouvellement, CRL expirée, LDAPS]
systemes: [Windows Server 2016+]
references: ["certutil -verify -urlfetch", "Get-ChildItem Cert:\\LocalMachine\\My"]
maj: 2026-12
---

## Symptômes

Avertissements de sécurité sur un site interne, échec LDAPS, RDP qui signale un certificat non valide, ou erreurs « La fonction de révocation n'a pas pu vérifier la révocation ».

## Diagnostic

```powershell
Get-ChildItem Cert:\LocalMachine\My | Select Subject, NotAfter, Thumbprint | Sort NotAfter
certutil -verify -urlfetch C:\temp\certificat.cer    # chaîne + accessibilité des CRL/AIA
```

- Certificat lui-même expiré, ou **CRL** de l'autorité expirée (tous les certificats deviennent invalides) ?

## Résolution

1. Certificat serveur issu de l'AC interne : `certlm.msc` > Personnel > Certificats > clic droit > **Toutes les tâches** > **Renouveler le certificat avec la même clé** (ou nouvelle demande avec le modèle).
2. Lier le nouveau certificat au service : IIS (liaisons HTTPS), RDP (`wmic /namespace:\\root\cimv2\TerminalServices PATH Win32_TSGeneralSetting Set SSLCertificateSHA1Hash="<empreinte>"`), LDAPS (redémarrage du DC ou rechargement).
3. **CRL expirée** : sur l'AC, `certutil -crl` pour publier une nouvelle liste ; pour une AC racine hors ligne, l'allumer, publier, copier la CRL vers le point de distribution.
4. Activer l'**inscription automatique** par GPO pour les certificats ordinateur afin d'éviter les oublis.

## Vérification

`certutil -verify -urlfetch` ne signale aucune erreur ; le service ne présente plus d'avertissement.

## Escalader si

Certificat de l'AC elle-même proche de l'expiration : projet de renouvellement d'AC (N3).

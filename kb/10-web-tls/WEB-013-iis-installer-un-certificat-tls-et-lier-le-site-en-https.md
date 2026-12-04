---
id: WEB-013
titre: "IIS : installer un certificat TLS et lier le site en HTTPS"
categorie: "Serveurs web et certificats > IIS"
niveau: N2
faq: false
mots_cles: [IIS, certificat, PFX, liaison HTTPS, SNI, Import-PfxCertificate, binding]
systemes: [Windows Server, IIS 10]
references: ["https://learn.microsoft.com/iis/manage/configuring-security/how-to-set-up-ssl-on-iis"]
maj: 2026-12
---

## Symptômes

Un site IIS doit passer en HTTPS, ou son certificat arrive à expiration.

## Diagnostic

1. Disposer du certificat avec sa **clé privée** (fichier `.pfx` protégé par mot de passe) et de la chaîne intermédiaire.
2. Liaisons actuelles : *Gestionnaire IIS* › site › *Liaisons*, ou `Get-WebBinding`.

## Résolution

1. Importer dans le magasin de l'**ordinateur** :

```powershell
$mdp = Read-Host -AsSecureString
Import-PfxCertificate -FilePath C:\certs\intranet.pfx -CertStoreLocation Cert:\LocalMachine\My -Password $mdp
```

2. Vérifier que les certificats intermédiaires sont présents (magasin *Autorités intermédiaires*).
3. Liaison HTTPS : site › *Liaisons* › *Ajouter* › type https, port 443, nom d'hôte, cocher **Exiger l'indication du nom du serveur (SNI)** si plusieurs sites partagent l'adresse, choisir le certificat.
4. Renouvellement : importer le nouveau certificat puis modifier la liaison pour le sélectionner ; supprimer l'ancien ensuite.
5. Redirection HTTP vers HTTPS : module URL Rewrite.

## Vérification

`https://intranet.entreprise.fr` s'ouvre sans avertissement ; la date d'expiration affichée est la nouvelle.

## Escalader si

La clé privée est absente (certificat importé sans elle) : refaire la demande ou récupérer le PFX complet auprès de l'émetteur.

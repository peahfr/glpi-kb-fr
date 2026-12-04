---
id: GLPI-011
titre: "GLPI : configurer l'authentification par l'annuaire LDAP / Active Directory"
categorie: "GLPI > Administration"
niveau: N2
faq: false
mots_cles: [GLPI, LDAP, Active Directory, authentification, LDAPS, import utilisateurs, synchronisation]
systemes: [GLPI 10 / 11, Active Directory]
references: ["https://glpi-user-documentation.readthedocs.io/fr/latest/modules/configuration/authentication/ldap.html"]
maj: 2026-12
---

## Symptômes

Les utilisateurs doivent se connecter à GLPI avec leur compte Active Directory, ou l'authentification LDAP existante échoue.

## Diagnostic

1. *Configuration › Authentification › Annuaires LDAP* : serveur, port, base DN, compte de liaison, filtre de connexion.
2. Bouton **Tester** sur la fiche de l'annuaire.
3. Le serveur GLPI joint-il le contrôleur de domaine (389 ou 636 pour LDAPS) ? L'extension PHP `ldap` est-elle installée ?

## Résolution

1. Paramètres typiques pour Active Directory :
   - serveur : nom d'un contrôleur de domaine (ou du domaine), port 636 avec LDAPS de préférence ;
   - base DN : `DC=entreprise,DC=local` (ou une unité d'organisation précise) ;
   - DN du compte : compte de service dédié en lecture seule ;
   - filtre de connexion : `(&(objectClass=user)(objectCategory=person)(!(userAccountControl:1.2.840.113556.1.4.803:=2)))` (exclut les comptes désactivés) ;
   - champ de l'identifiant : `samaccountname` (ou `userprincipalname`).
2. LDAPS : le serveur GLPI doit faire confiance à l'autorité qui a émis le certificat du DC (LIN-040).
3. Importer ou synchroniser les utilisateurs : *Administration › Utilisateurs › Liaison annuaire LDAP*, ou en ligne de commande avec la commande de synchronisation LDAP de la console GLPI (`php bin/console list` pour le nom exact selon la version), planifiée en cron.
4. Utiliser des règles d'affectation des habilitations (profils, entités) selon les groupes AD.

## Vérification

Un utilisateur AD se connecte avec son mot de passe habituel et obtient le bon profil.

## Escalader si

Compte de liaison qui expire régulièrement : le passer en mot de passe sans expiration avec rotation planifiée (UTIL-012).

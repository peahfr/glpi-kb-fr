---
id: BDD-015
titre: "SQL Server : connexion impossible (erreur 18456 ou serveur introuvable)"
categorie: "Bases de données > SQL Server"
niveau: N2
faq: false
mots_cles: [SQL Server, 18456, Login failed, erreur 26, erreur 40, SQL Browser, port 1433, instance nommée]
systemes: [SQL Server 2019 / 2022 / 2025]
references: ["https://learn.microsoft.com/sql/relational-databases/errors-events/mssqlserver-18456-database-engine-error"]
maj: 2026-12
---

## Symptômes

L'application affiche « Login failed for user » (18456), ou « A network-related or instance-specific error... (error: 26 / 40) ».

## Diagnostic

- **18456** : la connexion réseau fonctionne, l'**authentification** échoue. Le journal d'erreurs SQL Server indique un **état** (*State*) qui donne la cause : 8 mot de passe incorrect, 5 connexion inexistante, 38 ou 40 base par défaut inaccessible, 58 authentification SQL désactivée (mode Windows uniquement).
- **26 / 40** : le serveur n'est pas joint : nom ou instance incorrects, service arrêté, TCP/IP désactivé, port filtré, SQL Browser arrêté (instances nommées).

Test réseau : `Test-NetConnection srv-sql -Port 1433`.

## Résolution

1. 18456 : corriger le mot de passe ou créer la connexion ; activer l'authentification mixte si une connexion SQL est utilisée (redémarrage du service nécessaire) ; corriger la base par défaut.
2. 26/40 :
   - *SQL Server Configuration Manager* : activer TCP/IP, vérifier le port (fixe de préférence pour les instances nommées) ;
   - démarrer le service SQL Server Browser pour les instances nommées sans port fixe ;
   - ouvrir le port dans le pare-feu Windows et les pare-feux réseau ;
   - utiliser la bonne syntaxe : `srv-sql\INSTANCE` ou `srv-sql,1433`.

## Vérification

`sqlcmd -S srv-sql,1433 -U app -P ... -Q "SELECT @@VERSION"` répond.

## Escalader si

Échecs 18456 en rafale depuis une adresse inconnue : tentative d'attaque, bloquer l'adresse (SEC-022).

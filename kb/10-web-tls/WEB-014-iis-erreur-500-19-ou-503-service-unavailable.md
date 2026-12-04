---
id: WEB-014
titre: "IIS : erreur 500.19 ou 503 Service Unavailable"
categorie: "Serveurs web et certificats > IIS"
niveau: N2
faq: false
mots_cles: [IIS, 500.19, 503, pool d'applications arrêté, web.config, URL Rewrite, Rapid-Fail Protection]
systemes: [Windows Server, IIS 10]
references: ["https://learn.microsoft.com/troubleshoot/developer/webapps/iis/"]
maj: 2026-12
---

## Symptômes

Le site affiche « HTTP Error 500.19 - Internal Server Error » ou « HTTP Error 503. The service is unavailable ».

## Diagnostic

- **500.19** : IIS ne peut pas lire la configuration (`web.config` invalide, section verrouillée, **module manquant** comme URL Rewrite ou ASP.NET Core Module, droits de lecture insuffisants). Le message détaillé (consulté sur le serveur) indique la ligne fautive.
- **503** : le **pool d'applications** est arrêté. Journal *Système*, source *WAS* : motif (identité invalide, protection contre les échecs rapides après plusieurs plantages).

## Résolution

1. 500.19 : installer le module manquant (même version que sur l'ancien serveur), corriger la ligne du `web.config`, donner la lecture au groupe `IIS_IUSRS` sur le dossier du site.
2. 503 :
   - identité du pool en compte de service dont le mot de passe a expiré : mettre à jour le mot de passe dans les paramètres avancés du pool (ou utiliser une identité de pool / gMSA) ;
   - plantages répétés de l'application : consulter le journal *Application* et les journaux de l'application, corriger, puis démarrer le pool.
3. Redémarrer le pool : `Start-WebAppPool -Name "MonPool"`.

## Vérification

Le site répond en 200 et le pool reste démarré.

## Escalader si

Le pool s'arrête à nouveau après quelques requêtes : bug applicatif, transmettre les journaux à l'équipe de développement ou à l'éditeur.

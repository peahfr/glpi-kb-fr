---
id: FW-017
titre: "FortiGate : mot de passe administrateur perdu"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N3
faq: false
mots_cles: [FortiGate, mot de passe perdu, maintainer, console, réinitialisation, admin]
systemes: [FortiGate, FortiOS 7.x]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

Plus aucun compte administrateur ne fonctionne (mot de passe perdu, compte LDAP d'administration inopérant).

## Diagnostic

1. Vérifier d'abord s'il existe un autre compte administrateur local, un accès FortiManager ou une sauvegarde récente de la configuration (FW-012).
2. Disposer d'un **accès console** physique (câble série ou USB) : la procédure n'est pas possible à distance.

## Résolution

1. Redémarrer l'équipement en restant connecté à la console.
2. Dès l'apparition de l'invite de connexion, dans la courte fenêtre qui suit le démarrage, se connecter avec le compte `maintainer` ; le mot de passe est `bcpb` suivi du numéro de série en majuscules (indiqué sur l'étiquette ou dans la sortie console).
3. Redéfinir le mot de passe du compte `admin` :

```text
config system admin
    edit admin
        set password <nouveau mot de passe>
    next
end
```

4. Si le compte `maintainer` a été désactivé (`set admin-maintainer disable`), seule une remise à zéro de l'équipement est possible, suivie d'une restauration de configuration.

## Vérification

Connexion avec le nouveau mot de passe ; ranger immédiatement le secret dans le coffre-fort de l'équipe (SEC-023).

## Escalader si

Équipement en production sans sauvegarde : prévoir l'intervention en heures creuses, car la procédure impose un redémarrage.

---
id: ENTRA-004
titre: "Intune : un appareil est non conforme"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Intune"
niveau: N2
faq: false
mots_cles: [Intune, non conforme, conformité, Portail d'entreprise, synchronisation, BitLocker, version minimale, Defender]
systemes: [Microsoft Intune, Windows 10/11, iOS, Android]
references: ["Intune > Appareils > l'appareil > Conformité de l'appareil"]
maj: 2026-12
---

## Symptômes

L'utilisateur est bloqué par l'accès conditionnel (AADSTS53000) ou voit « Votre appareil ne répond pas aux exigences de votre organisation ».

## Diagnostic

1. Intune > **Appareils** > l'appareil > **Conformité de l'appareil** : stratégie et paramètre en échec (BitLocker, version de l'OS, antivirus, mot de passe, Secure Boot…).
2. Dernière synchronisation : si ancienne, l'état est peut-être juste obsolète.
3. Sur Windows : `dsregcmd /status` (joint à Entra ? inscrit MDM ?).

## Résolution

1. Forcer une synchronisation : Intune > appareil > **Synchroniser**, ou sur l'appareil : **Portail d'entreprise** > **Vérifier l'accès** (Paramètres > Synchroniser).
2. Corriger le paramètre : installer les mises à jour (version minimale), activer BitLocker, mettre à jour Defender, définir un code de verrouillage sur mobile.
3. Statut « Non évalué » ou « En période de grâce » : attendre la fin de l'évaluation (jusqu'à 8 h) ou synchroniser à nouveau.
4. Appareil supprimé d'Entra mais pas d'Intune : désinscrire puis réinscrire l'appareil.

## Vérification

Intune affiche **Conforme** et l'utilisateur accède à ses applications.

## Escalader si

Une stratégie rend non conforme une grande partie du parc : la passer en mode non bloquant le temps d'analyser.

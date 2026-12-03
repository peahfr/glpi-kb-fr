---
id: SEC-009
titre: "Perte ou vol d'un ordinateur ou d'un téléphone, clé USB suspecte"
categorie: "Sécurité et réponse à incident > Appareils"
niveau: N1
faq: false
mots_cles: [PC volé, téléphone perdu, perte appareil, effacement à distance, Intune wipe, clé USB trouvée, BitLocker, déclaration]
systemes: [Windows, iOS, Android, Microsoft Intune]
references: ["Intune > Appareils > Réinitialisation / Mise hors service / Verrouillage à distance"]
maj: 2026-12
---

## Symptômes

Un collaborateur signale la perte ou le vol de son ordinateur portable ou de son téléphone professionnel ; ou une clé USB inconnue a été trouvée ou reçue.

## Diagnostic

Recueillir : date, heure, lieu, circonstances, appareil (numéro d'inventaire GLPI), appareil chiffré (BitLocker) ? Données sensibles stockées localement ?

## Résolution

**Appareil perdu ou volé** :
1. Révoquer les sessions et changer le mot de passe de l'utilisateur (ENTRA-011, UTIL-003).
2. Intune : **Verrouillage à distance** si l'appareil peut être retrouvé ; **Réinitialisation** (effacement complet) pour un appareil volé ; **Mise hors service** (données professionnelles seulement) pour un téléphone personnel.
3. Désactiver l'appareil dans Entra ID / l'AD, retirer ses certificats VPN/Wi-Fi.
4. Vérifier que le disque était chiffré : sans chiffrement, évaluer les données exposées (possible notification CNIL).
5. Faire déclarer le vol à la police (récépissé pour l'assurance) et mettre à jour la fiche dans GLPI (statut « volé »).

**Clé USB inconnue** :
1. **Ne pas la brancher**, ni sur un poste ni « juste pour voir ».
2. La remettre au responsable sécurité, qui l'analysera sur une machine isolée dédiée, ou la détruira.

## Vérification

Sessions révoquées, appareil effacé ou bloqué, déclaration faite, inventaire à jour.

## Escalader si

Appareil non chiffré contenant des données personnelles ou sensibles : prévenir le DPO/la sécurité immédiatement.

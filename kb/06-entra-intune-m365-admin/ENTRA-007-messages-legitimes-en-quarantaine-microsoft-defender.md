---
id: ENTRA-007
titre: "Messages légitimes en quarantaine Microsoft Defender"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Exchange Online"
niveau: N2
faq: false
mots_cles: [quarantaine, Defender for Office 365, faux positif, libérer message, liste d'autorisation, Tenant Allow/Block List]
systemes: [Exchange Online, Microsoft Defender for Office 365]
references: ["https://security.microsoft.com/quarantine", "Soumissions (Submissions)"]
maj: 2026-12
---

## Symptômes

Des messages attendus (factures, partenaires) sont mis en quarantaine et n'arrivent pas.

## Diagnostic

1. https://security.microsoft.com/quarantine : filtrer par destinataire ; relever la **raison** (spam, hameçonnage, programme malveillant, règle de transport).
2. Analyser l'en-tête et le contenu avant de libérer : **un message classé « hameçonnage à haut niveau de confiance » ne se libère pas sans vérification**.

## Résolution

1. Message légitime : **Libérer** vers le destinataire, en cochant **Signaler le message à Microsoft** comme faux positif.
2. Soumettre l'expéditeur dans **Soumissions** > *Courriers électroniques* > *Je n'ai pas dû être bloqué* : Microsoft crée une entrée d'autorisation temporaire dans la **liste Autoriser/Bloquer du locataire**.
3. Corriger chez l'expéditeur la cause réelle (SPF/DKIM/DMARC absents : ENTRA-008) plutôt que multiplier les exceptions.
4. Donner aux utilisateurs le droit de demander la libération via une stratégie de quarantaine adaptée.

## Vérification

Le message est remis ; les messages suivants de l'expéditeur arrivent en boîte de réception.

## Escalader si

Le message contient un lien ou une pièce jointe malveillante confirmée : ne pas libérer, traiter selon SEC-004.

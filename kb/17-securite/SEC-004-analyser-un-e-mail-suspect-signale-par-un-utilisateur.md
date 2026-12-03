---
id: SEC-004
titre: "Analyser un e-mail suspect signalé par un utilisateur"
categorie: "Sécurité et réponse à incident > Hameçonnage"
niveau: N2
faq: false
mots_cles: [analyse en-têtes, mail suspect, Return-Path, Received, SPF DKIM DMARC, URL suspecte, pièce jointe, bac à sable]
systemes: [Microsoft 365, Outlook]
references: ["Microsoft Message Header Analyzer", "Defender > Explorer"]
maj: 2026-12
---

## Symptômes

Un utilisateur signale un message qu'il juge suspect (expéditeur inconnu, urgence, lien, pièce jointe, demande de paiement).

## Diagnostic

1. Récupérer le message **original** (transféré en pièce jointe `.eml`/`.msg`, ou via le bouton Signaler / Defender) et ne jamais cliquer sur les liens depuis un poste de production.
2. **En-têtes** (Outlook : Fichier > Propriétés > En-têtes Internet) :
   - `From` affiché vs `Return-Path` / `Reply-To` (réponse redirigée vers un autre domaine ?) ;
   - `Authentication-Results` : `spf=`, `dkim=`, `dmarc=` (échec = usurpation probable) ;
   - chaîne `Received` : serveur d'origine réel.
3. **Liens** : survoler pour lire la vraie URL ; domaine ressemblant (typosquat), raccourcisseur ; analyser avec un service de réputation (VirusTotal, urlscan.io) sans soumettre de données internes.
4. **Pièces jointes** : extension réelle (`.html`, `.iso`, `.lnk`, macro Office, archive protégée par mot de passe = signaux forts) ; analyse en bac à sable.
5. Combien d'utilisateurs ont reçu le même message ? (Defender > Explorer / Suivi des messages.)

## Résolution

1. Message malveillant : le **purger** de toutes les boîtes (Explorer > *Suppression réversible/définitive*), bloquer expéditeur, domaine et URL dans la liste Autoriser/Bloquer du locataire.
2. Vérifier si des utilisateurs ont cliqué (rapports de clics Safe Links) et appliquer SEC-001 pour eux.
3. Message légitime : répondre à l'utilisateur et le remercier ; ajuster si besoin les règles (ENTRA-007).
4. Partager un court retour pédagogique avec l'utilisateur.

## Vérification

Plus aucune copie dans les boîtes, utilisateurs ayant cliqué traités.

## Escalader si

Hameçonnage ciblé (direction, finance) ou campagne massive : alerter la sécurité et communiquer à tous les utilisateurs.

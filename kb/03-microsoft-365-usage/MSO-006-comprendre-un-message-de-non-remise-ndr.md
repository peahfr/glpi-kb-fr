---
id: MSO-006
titre: "Comprendre un message de non-remise (NDR)"
categorie: "Microsoft 365 (utilisateurs) > Outlook"
niveau: N1
faq: false
mots_cles: [non-remise, NDR, 550 5.1.1, 550 5.7.1, 554 5.4.14, 5.2.2, rejet, Undeliverable]
systemes: [Exchange Online]
references: ["Codes d'état SMTP (RFC 3463)"]
maj: 2026-12
---

## Symptômes

L'utilisateur reçoit « Impossible de remettre le message » / « Undeliverable » après un envoi.

## Diagnostic

Lire le **code d'état** (format `5.x.x` = échec définitif, `4.x.x` = temporaire) et le serveur qui a rejeté le message.

| Code | Signification | Action |
|---|---|---|
| 5.1.1 / 5.1.10 | Destinataire inexistant | Vérifier l'orthographe de l'adresse, vider l'entrée de saisie semi-automatique |
| 5.2.2 | Boîte du destinataire pleine | Contacter le destinataire autrement |
| 5.7.1 / 5.7.133 | Envoi non autorisé (groupe restreint, liste noire) | Vérifier les restrictions du groupe ou la réputation de l'expéditeur |
| 5.7.708 / 5.7.750 | Compte/locataire bloqué pour envoi suspect | Incident de sécurité possible (SEC-002) |
| 5.4.1 / 5.4.14 | Domaine introuvable ou boucle de routage | Erreur DNS côté destinataire ou connecteur |
| 4.x.x | Retard temporaire | Attendre, le serveur réessaie |
| 5.3.4 / 5.2.3 | Message trop volumineux | Envoyer un lien OneDrive au lieu de la pièce jointe |

## Résolution

1. Adresse mal saisie : dans le champ À, supprimer la suggestion erronée (croix à droite de la saisie semi-automatique) puis retaper l'adresse.
2. Pièce jointe trop lourde : partager un lien OneDrive.
3. Rejet par le serveur distant (liste noire, SPF) : transmettre le NDR complet au N2.

## Vérification

Un nouvel envoi est remis sans retour d'erreur.

## Escalader si

Codes 5.7.x répétés vers plusieurs domaines externes : problème de réputation ou de configuration du domaine (ENTRA-008).

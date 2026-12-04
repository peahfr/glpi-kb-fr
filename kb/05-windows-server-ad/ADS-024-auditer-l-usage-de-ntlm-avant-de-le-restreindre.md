---
id: ADS-024
titre: "Auditer l'usage de NTLM avant de le restreindre"
categorie: "Windows Server et Active Directory > Sécurité AD"
niveau: N3
faq: false
mots_cles: [NTLM, NTLMv1, Kerberos, audit NTLM, événement 8004, LmCompatibilityLevel, durcissement]
systemes: [Windows Server, Active Directory, Windows 11]
references: ["https://learn.microsoft.com/windows/security/threat-protection/security-policy-settings/network-security-restrict-ntlm-audit-ntlm-authentication-in-this-domain"]
maj: 2026-12
---

## Symptômes

Un audit de sécurité recommande de désactiver NTLMv1 puis de réduire NTLM, protocole ancien que Microsoft prévoit de retirer progressivement ; personne ne sait quelles applications l'utilisent encore.

## Diagnostic

1. Activer l'audit sur les contrôleurs de domaine (GPO *Paramètres de sécurité › Options de sécurité*) :
   - « Sécurité réseau : restreindre NTLM : auditer l'authentification NTLM dans ce domaine » → *Activer tout* ;
   - « Sécurité réseau : restreindre NTLM : auditer le trafic NTLM entrant » → *Activer l'audit pour tous les comptes*.
2. Lire les journaux `Microsoft-Windows-NTLM/Operational` sur les DC (événements 8004 : compte, poste source, serveur cible).
3. Repérer NTLMv1 : événements 4624 dont le champ *Nom du package (NTLM uniquement)* vaut `NTLM V1`.

## Résolution

1. Laisser l'audit tourner plusieurs semaines (cycles mensuels compris).
2. Pour chaque source : corriger la cause (accès par adresse IP au lieu du nom, SPN manquant, application configurée en NTLM, équipement ancien).
3. Désactiver **NTLMv1** en priorité : GPO « Niveau d'authentification LAN Manager » → *Envoyer uniquement les réponses NTLMv2. Refuser LM et NTLM*.
4. Restreindre ensuite NTLM par exceptions (liste des serveurs autorisés), par étapes.

## Vérification

Plus aucun événement NTLMv1 ; la liste des exceptions NTLM est documentée et réduite.

## Escalader si

Équipement ou application incapable de faire du Kerberos : inscrire le risque et planifier son remplacement.

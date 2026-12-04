---
id: NET-029
titre: "Cisco IOS : mot de passe enable perdu, reprendre la main sur un routeur ou un commutateur"
categorie: "Réseau > Cisco IOS / IOS-XE"
niveau: N3
faq: false
mots_cles: [Cisco, password recovery, enable secret, confreg 0x2142, ROMMON, SWITCH_IGNORE_STARTUP_CFG]
systemes: [Cisco IOS, Cisco IOS-XE, Catalyst 9000, ISR]
references: ["https://www.cisco.com/c/en/us/support/docs/routers/2800-series-integrated-services-routers/112033-c2800-password-recovery-00.html"]
maj: 2026-12
---

## Symptômes

Plus personne ne connaît le mot de passe `enable` (ou les comptes locaux) d'un équipement Cisco, et aucun serveur AAA ne répond.

## Diagnostic

1. Chercher d'abord une sauvegarde de configuration récente (NET-030) ou un coffre-fort de mots de passe (SEC-023).
2. La procédure exige un **accès console physique** et un **redémarrage** : prévoir une fenêtre de maintenance.

## Résolution

**Routeur (ISR) :**
1. Interrompre le démarrage (`Break` dans le terminal) pour arriver au prompt `rommon`.
2. `confreg 0x2142` puis `reset` : le routeur démarre sans lire la configuration enregistrée.
3. Refuser l'assistant de configuration, puis `enable` et `copy startup-config running-config`.
4. `configure terminal` → `enable secret <nouveau>` → `config-register 0x2102` → `end` → `write memory`.

**Commutateur Catalyst 9000 :** maintenir le bouton *Mode* au démarrage pour obtenir le prompt `switch:`, puis `SWITCH_IGNORE_STARTUP_CFG=1` et `boot`. Une fois démarré : `copy startup-config running-config`, changer le mot de passe, puis remettre `no system ignore startup-config switch all` et `write memory`.

## Vérification

Après un redémarrage normal, l'équipement charge sa configuration et accepte le nouveau mot de passe.

## Escalader si

La récupération a été désactivée (`no service password-recovery`) : seule une remise à zéro est possible, suivie d'une restauration de la configuration.

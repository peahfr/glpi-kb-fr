---
id: SUP-015
titre: "Centreon ou Nagios : un service reste en UNKNOWN ou CRITICAL sans raison"
categorie: "Supervision et observabilité > Centreon et Nagios"
niveau: N2
faq: false
mots_cles: [Centreon, Nagios, UNKNOWN, CRITICAL, plugin, sonde, timeout, NRPE, SNMP]
systemes: [Centreon, Nagios, Icinga]
references: ["https://docs.centreon.com", "https://nagios-plugins.org/doc/guidelines.html"]
maj: 2026-12
---

## Symptômes

Un service affiche UNKNOWN (ou CRITICAL) alors que l'application fonctionne.

## Diagnostic

Exécuter la **commande exacte** de la sonde sur le collecteur (poller), avec le compte du moteur de supervision :

```bash
sudo -u centreon-engine /usr/lib/centreon/plugins/centreon_linux_snmp.pl --plugin=os::linux::snmp::plugin --mode=cpu --hostname=10.0.0.21 --snmp-community=<communauté> --snmp-version=2c
echo $?
```

- Code retour : `0` OK, `1` WARNING, `2` CRITICAL, `3` UNKNOWN.
- UNKNOWN : erreur du plugin (argument, dépendance Perl/Python manquante, timeout, réponse inattendue).

## Causes probables

- Délai de réponse trop court pour un équipement lent (`--timeout`).
- Identifiants SNMP ou agent (NRPE, NSClient++) modifiés côté cible (NET-041).
- Plugin mis à jour avec des arguments différents.
- Droits insuffisants du compte qui exécute la sonde.

## Résolution

1. Corriger les arguments ou les identifiants dans le modèle de service.
2. Augmenter le délai si la cible est lente.
3. Installer la dépendance manquante indiquée par le plugin.
4. Exporter la configuration vers le collecteur (Centreon : *Exporter la configuration* puis redémarrer ou recharger le moteur).

## Vérification

La commande renvoie le code attendu en ligne de commande et le service repasse au bon état dans l'interface.

## Escalader si

Nombreux services UNKNOWN sur un même collecteur : vérifier la charge et la connectivité du collecteur lui-même.

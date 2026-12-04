---
id: GCP-008
titre: "Google Cloud : un flux est bloqué par les règles de pare-feu VPC"
categorie: "Google Cloud > Réseau GCP"
niveau: N2
faq: false
mots_cles: [pare-feu VPC, firewall rules, tags réseau, priorité, Connectivity Tests, journalisation des règles]
systemes: [Google Cloud VPC, Compute Engine, GKE]
references: ["https://cloud.google.com/firewall/docs/firewalls", "https://cloud.google.com/network-intelligence-center/docs/connectivity-tests/concepts/overview"]
maj: 2026-12
---

## Symptômes

Une VM n'est pas joignable sur un port depuis une autre VM ou depuis le site.

## Diagnostic

1. Règles de pare-feu VPC : elles s'appliquent selon une **cible** (toutes les instances, **tags réseau** ou **comptes de service**), une direction et une **priorité** (plus le nombre est petit, plus la règle est prioritaire). Le trafic entrant est refusé par défaut (règle implicite).
2. **Connectivity Tests** (Network Intelligence Center) : simule le chemin et indique la règle ou la route qui bloque.
3. Activer la **journalisation** sur la règle concernée pour voir les correspondances.
4. Stratégies de pare-feu hiérarchiques (organisation, dossier) qui peuvent primer.

## Résolution

1. Créer une règle entrante précise :

```bash
gcloud compute firewall-rules create allow-app-8443 --network=vpc-prod \
  --direction=INGRESS --action=ALLOW --rules=tcp:8443 \
  --source-ranges=10.10.0.0/16 --target-tags=app --priority=900
```

2. Ajouter le tag réseau `app` à la VM cible.
3. Vérifier qu'aucune règle *deny* de priorité plus forte (ou une stratégie hiérarchique) ne s'applique.

## Vérification

Connectivity Tests renvoie « Reachable » et la connexion fonctionne.

## Escalader si

Règle bloquante au niveau organisation : décision de l'équipe sécurité cloud.

---
id: GCP-001
titre: "Google Cloud : VM Compute Engine injoignable en SSH"
categorie: "Google Cloud > Compute Engine"
niveau: N2
faq: false
mots_cles: [Compute Engine, SSH GCP, règle de pare-feu VPC, IAP, Identity-Aware Proxy, OS Login, gcloud compute ssh, console série]
systemes: [Google Compute Engine]
references: ["gcloud compute ssh --tunnel-through-iap", "gcloud compute instances get-serial-port-output"]
maj: 2026-12
---

## Symptômes

`gcloud compute ssh` ou un client SSH expire, ou renvoie `Permission denied (publickey)`.

## Diagnostic

1. Journal de démarrage : `gcloud compute instances get-serial-port-output vm-web01 --zone europe-west9-a`.
2. **Règles de pare-feu VPC** : une règle autorise-t-elle TCP 22 vers la VM (par *tag* réseau ou compte de service) depuis la source ? Pour IAP, la plage source est `35.235.240.0/20`.
3. **Connectivity Tests** (Network Intelligence Center) pour analyser le chemin.
4. Authentification : **OS Login** activé (`enable-oslogin=TRUE`) ? L'utilisateur a-t-il le rôle `roles/compute.osLogin` (ou `osAdminLogin`) ?

## Résolution

1. Passer par **IAP** (aucune IP publique ni port ouvert sur Internet) :

```bash
gcloud compute firewall-rules create autoriser-iap-ssh --network vpc-prod \
  --allow tcp:22 --source-ranges 35.235.240.0/20 --target-tags ssh-iap
gcloud compute ssh vm-web01 --zone europe-west9-a --tunnel-through-iap
```

   (rôle `roles/iap.tunnelResourceAccessor` requis.)
2. OS Login : attribuer le rôle adéquat à l'utilisateur ou au groupe plutôt que gérer des clés dans les métadonnées.
3. Système bloqué (disque plein, fstab) : **console série** interactive (`gcloud compute connect-to-serial-port`, à activer) ou disque monté sur une VM de secours.

## Vérification

Session SSH ouverte via IAP.

## Escalader si

Règles de pare-feu héritées d'une politique d'organisation (*hierarchical firewall policies*) : équipe réseau cloud.

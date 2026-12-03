---
id: K8S-010
titre: "Certificats d'un cluster kubeadm expirés"
categorie: "Kubernetes > Plan de contrôle"
niveau: N3
faq: false
mots_cles: [kubeadm certs, certificat expiré, x509 certificate has expired, apiserver, renouvellement, admin.conf]
systemes: [Kubernetes kubeadm 1.28+]
references: ["kubeadm certs check-expiration", "kubeadm certs renew all"]
maj: 2026-12
---

## Symptômes

`kubectl` renvoie `x509: certificate has expired or is not yet valid` ; plan de contrôle inaccessible, souvent **un an** après l'installation (les certificats kubeadm durent un an par défaut).

## Diagnostic

Sur un nœud du plan de contrôle :

```bash
kubeadm certs check-expiration
```

## Résolution

1. Renouveler tous les certificats (sur **chaque** nœud du plan de contrôle) :

```bash
kubeadm certs renew all
```

2. Redémarrer les composants statiques pour qu'ils chargent les nouveaux certificats : déplacer temporairement les manifestes puis les remettre :

```bash
mkdir /tmp/manifests && mv /etc/kubernetes/manifests/*.yaml /tmp/manifests/
sleep 20 && mv /tmp/manifests/*.yaml /etc/kubernetes/manifests/
```

3. Mettre à jour votre kubeconfig : `cp /etc/kubernetes/admin.conf ~/.kube/config`.
4. Kubelet : la rotation automatique de ses certificats client (`rotateCertificates: true`) doit être active.
5. **Prévention** : les mises à niveau `kubeadm upgrade` renouvellent les certificats ; mettre à jour le cluster au moins une fois par an et superviser l'expiration.

## Vérification

`kubeadm certs check-expiration` affiche des dates à un an et `kubectl get nodes` répond.

## Escalader si

Certificat de l'AC du cluster expiré (10 ans par défaut) : procédure de renouvellement d'AC complète.

---
id: DOCK-014
titre: "Scanner une image de conteneur à la recherche de vulnérabilités (Trivy)"
categorie: "Conteneurs (Docker / Podman) > Sécurité des images"
niveau: N2
faq: false
mots_cles: [Trivy, scan image, CVE, vulnérabilités, conteneur, CI, SBOM]
systemes: [Trivy, Docker, GitLab CI, GitHub Actions]
references: ["https://trivy.dev"]
maj: 2026-12
---

## Symptômes

On veut savoir si les images utilisées en production contiennent des vulnérabilités connues, ou bloquer en CI les images trop vulnérables.

## Diagnostic

```bash
trivy image --severity HIGH,CRITICAL registry.entreprise.local/app:1.4.2
```

Le rapport liste les paquets vulnérables, la CVE, la version installée et la version corrigée.

## Résolution

1. Reconstruire l'image sur une **image de base à jour** (souvent la majorité des vulnérabilités viennent de la base) ; préférer des bases minimales (DOCK-010).
2. Mettre à jour les dépendances applicatives signalées.
3. En CI, faire échouer le pipeline sur les vulnérabilités critiques corrigeables :

```bash
trivy image --exit-code 1 --severity CRITICAL --ignore-unfixed registry.entreprise.local/app:${CI_COMMIT_SHA}
```

4. Documenter les exceptions dans un fichier `.trivyignore` avec une justification et une date de revue.
5. Comme pour tout outil de la chaîne CI, épingler la version (ou l'empreinte) de l'outil et de l'action utilisée, et vérifier sa provenance.

## Vérification

Le nouveau scan ne montre plus de vulnérabilité critique corrigeable, et le pipeline bloque bien une image non conforme.

## Escalader si

Vulnérabilité critique sans correctif dans une image en production exposée : évaluer l'exploitabilité avec la sécurité (SEC-008).

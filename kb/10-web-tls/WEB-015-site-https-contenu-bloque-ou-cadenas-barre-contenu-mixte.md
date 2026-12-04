---
id: WEB-015
titre: "Site HTTPS : contenu bloqué ou cadenas barré (contenu mixte)"
categorie: "Serveurs web et certificats > Applications web"
niveau: N2
faq: false
mots_cles: [contenu mixte, mixed content, HTTPS, cadenas, HSTS, images bloquées, Content-Security-Policy]
systemes: [Navigateurs, Nginx, Apache, CMS]
references: ["https://developer.mozilla.org/fr/docs/Web/Security/Mixed_content"]
maj: 2026-12
---

## Symptômes

Après passage en HTTPS, certaines images, feuilles de style ou scripts ne se chargent plus, ou le cadenas affiche un avertissement.

## Diagnostic

Console du navigateur : messages « Mixed Content: The page at 'https://...' was loaded over HTTPS, but requested an insecure resource 'http://...' ». Les ressources appelées en `http://` depuis une page `https://` sont bloquées.

## Résolution

1. Remplacer les URL absolues `http://` par `https://` (ou des chemins relatifs) dans le code, les modèles ou la base de données du CMS (outil de recherche-remplacement adapté au CMS).
2. Mettre à jour l'URL du site dans la configuration de l'application.
3. Derrière un reverse proxy, transmettre le protocole d'origine (WEB-011) pour que l'application génère des liens en https.
4. En complément, l'en-tête `Content-Security-Policy: upgrade-insecure-requests` demande au navigateur de passer automatiquement les ressources en https.
5. Une fois tout en HTTPS, activer HSTS progressivement (durée courte, puis plus longue).

## Vérification

La console ne montre plus d'erreur de contenu mixte et le cadenas est normal.

## Escalader si

Ressources provenant d'un site tiers qui ne propose pas HTTPS : les héberger localement ou trouver une alternative.

---
id: SEC-023
titre: "Mettre en place un coffre-fort de mots de passe pour l'équipe informatique"
categorie: "Sécurité et réponse à incident > Secrets"
niveau: N2
faq: false
mots_cles: [coffre-fort, gestionnaire de mots de passe, Vaultwarden, Bitwarden, KeePassXC, break glass, secrets]
systemes: [Bitwarden, Vaultwarden, KeePassXC]
references: ["https://bitwarden.com/help/", "https://keepassxc.org/docs/", "https://cyber.gouv.fr"]
maj: 2026-12
---

## Symptômes

Les mots de passe des équipements et comptes de service sont dans un fichier Excel partagé, un carnet ou la mémoire d'une seule personne ; après un départ, plus personne n'a accès à un pare-feu.

## Diagnostic

Besoins à couvrir :
1. Partage par **équipe** avec droits différents (réseau, systèmes, prestataires).
2. **Traçabilité** de qui consulte quoi.
3. Double authentification pour l'accès au coffre.
4. **Continuité** : accès de secours si le coffre ou son administrateur est indisponible.

## Résolution

1. Choisir un outil : Bitwarden (offre éditeur, ou serveur compatible Vaultwarden auto-hébergé) pour le partage en équipe ; KeePassXC (fichier chiffré) pour un usage simple ou hors ligne.
2. Structurer en collections par périmètre, appliquer le moindre privilège.
3. Migrer les secrets existants, puis **changer** ceux qui étaient stockés en clair.
4. Comptes de secours (*break glass* : administrateur général Microsoft 365, Admin du domaine de secours, pare-feu) : enveloppe scellée ou export chiffré stocké dans un coffre physique, testé une fois par an.
5. Supprimer l'ancien fichier Excel après migration.

## Vérification

Chaque équipement critique a ses identifiants dans le coffre, deux personnes au moins y ont accès, et le test d'accès de secours est documenté.

## Escalader si

Coffre auto-hébergé : il devient un actif critique, à sauvegarder, mettre à jour et superviser comme tel.

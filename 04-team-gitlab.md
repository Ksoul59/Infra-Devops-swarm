# Team GitLab — Du commit à l’image

**Objectif.** Un commit validé publie une image identifiable dans Harbor.

## À réaliser

1. Installer GitLab CE en Compose avec HTTPS natif. Créer les comptes nominatifs, les projets des équipes, le projet privé `deploiement-prod` et le projet applicatif `demo-app`. Protéger la branche `main` du projet applicatif.
2. Enregistrer un Runner Docker sur `runner01`. Lancer un job simple qui clone le dépôt. Installer la racine publique pour le Runner et les jobs qui vérifient le TLS. Si le build utilise le socket Docker, réserver le Runner aux jobs approuvés du projet sur une branche protégée.
3. Partir de [l’exemple Flask fourni](../demo-app/README.md) ou écrire une petite application Python qui écoute sur `0.0.0.0:8000`. La route `/` affiche le SHA du commit embarqué dans l’image et `/health` renvoie HTTP 200. Écrire un test simple et un Dockerfile.
4. Configurer deux étapes CI : **tester**, puis **construire et publier** dans `harbor.devops.lab/dev/demo-app` avec le SHA complet comme tag. Utiliser des variables CI protégées pour les identifiants Harbor. Donner à la Team Swarm la référence publiée, de préférence par digest.

## À montrer

Un pipeline vert, le tag du commit dans Harbor et le même SHA affiché par l’application déployée par la Team Swarm. Commencer par faire fonctionner chaque étape séparément.

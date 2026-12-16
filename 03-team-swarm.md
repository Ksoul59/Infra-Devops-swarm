# Team Swarm — Héberger l’application

**Objectif.** Déployer l’image de Harbor et afficher sa version en HTTPS.

## À réaliser

1. Depuis `infra`, installer Docker Engine et former un Swarm avec trois managers et trois workers. Vérifier `docker node ls` avant de poursuivre. Protéger les jetons de rattachement.
2. Déployer une stack dev avec un réplica. L’application écoute sur le port interne 8000, sur l’overlay `app-dev_net`. Valider le démarrage avec une image de test si le pipeline est en cours de montage.
3. Déployer **Traefik dans Swarm**, avec TCP 80/443 en ingress. Une instance sur un worker suffit pour la première recette. Configurer une route pour `app-dev.devops.lab` vers `http://demo-dev:8000` sur le même overlay, par exemple avec le File Provider. Charger le certificat commun et sa clé via des secrets Docker. Publier les ports de Traefik et garder le port 8000 sur l’overlay.
4. Livrer `playbooks/deploy.yml` pour déployer depuis infra une référence `app_image` issue de Harbor. Appliquer le rôle `trust_ca` sur chaque nœud Docker. Sur un manager, utiliser le robot en lecture et `--with-registry-auth` pour le déploiement. Vérifier le service et `/health` avant de conclure.

## À montrer

Les six nœuds `Ready`, le déploiement d’une image du pipeline depuis infra et la version affichée via Traefik. Pour diagnostiquer un échec, vérifier dans l’ordre les tâches de la stack, le pull Harbor, puis la route et les réseaux Traefik.

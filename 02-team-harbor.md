# Team Harbor — Un registre d’images privé

**Objectif.** GitLab CI peut publier une image et Swarm peut la récupérer.

## À réaliser

1. Installer Harbor sur `harbor.devops.lab` avec Docker Compose. Activer le HTTPS natif avec la chaîne et la clé fournies par la Team PKI.
2. Créer le projet privé `dev`. Fournir à la Team GitLab un compte robot autorisé à pousser et à tirer les images. Fournir à la Team Swarm un robot limité au pull. Transmettre les identifiants par un canal protégé.
3. Faire un premier push et pull avec une petite image de test avant d’attendre le pipeline. Si Docker refuse le certificat, vérifier le rôle `trust_ca` sur la machine qui effectue le pull.

## Convention d’image

Utiliser `harbor.devops.lab/<projet>/<application>:<SHA-complet-du-commit>`. Exemple pour le TP :

- `harbor.devops.lab/dev/demo-app:a1b2c3d4e5f678901234567890abcdef12345678`
- Si une promotion est ajoutée, le même tag peut être copié dans `harbor.devops.lab/prod/demo-app:a1b2c3d4e5f678901234567890abcdef12345678`. Vérifier que le digest est identique.

Exemple de référence par digest pour le déploiement : `harbor.devops.lab/dev/demo-app@sha256:0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef` (digest fictif).

## À montrer

Le tag du commit dans Harbor et un pull réussi avec le robot de lecture.

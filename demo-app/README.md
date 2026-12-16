# Application Flask de démonstration

L’application écoute sur le port 8000. `/` renvoie son nom et le SHA du commit embarqué dans l’image. `/health` renvoie HTTP 200.

## Essayer en local

Depuis ce dossier, avec Python :

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m unittest -v
flask --app app run --port 8000
```

Dans un autre terminal :

```sh
curl -fsS http://localhost:8000/
curl -fsS http://localhost:8000/health
```

La version affichée en local est `local`. Le serveur Flask intégré suffit pour cette démonstration.

## Lancer le pipeline dans GitLab

1. Copier le contenu de ce dossier, fichiers cachés compris, à la racine du projet GitLab `demo-app`.
2. Protéger la branche par défaut et affecter au projet le Runner Docker dédié et protégé du TP. Le job de publication utilise le socket Docker du Runner. Si le Runner exige un tag, ajouter son tag aux jobs.
3. Vérifier la confiance de la CA du TP sur le Runner, son moteur Docker et les conteneurs clients qui accèdent à Harbor ou GitLab. Préparer le projet privé `dev` dans Harbor.
4. Dans les variables CI/CD du projet, déclarer `HARBOR_USER` et `HARBOR_PASSWORD` avec les identifiants du robot de publication. Protéger les deux variables et masquer le mot de passe.
5. Pousser un commit sur la branche par défaut protégée. Après les tests, le pipeline publie `harbor.devops.lab/dev/demo-app:<SHA-du-commit>` et affiche la référence par digest dans le journal du job `publish`.

Transmettre cette référence à la Team Swarm pour le déploiement Ansible depuis `infra`. Le SHA affiché par l’application doit correspondre au commit publié.

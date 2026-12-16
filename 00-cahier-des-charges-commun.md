# Cahier commun — Une première livraison DevOps

## Objectif

Partir d’un commit GitLab et afficher la version de l’application déployée sur `https://app-dev.devops.lab`. Le parcours obligatoire se déroule en dev. Le dépôt de déploiement prod est préparé pour une suite éventuelle.

| Équipe | Stagiaires | Résultat à montrer |
|---|---:|---|
| Team PKI | 2 | Les noms résolvent, les horloges sont synchronisées et les clients valident le HTTPS |
| Team Harbor | 3 | Une image est publiée et récupérée depuis un projet privé |
| Team Swarm | 3 | Trois managers, trois workers et une application accessible via Traefik |
| Team GitLab | 3 | Un commit déclenche le test, le build et la publication de l’image |

## Point de départ commun

Créer les six VM Debian manuellement dans Proxmox et réserver six PC Linux pour Swarm. Utiliser le [plan d’adressage](09-dossier-architecture.md) et les [paramètres communs](10-parametres-communs.yml). Le formateur confirme en début de TP le masque, la passerelle, le DNS amont et les accès. Toutes les machines utilisent le DNS et le NTP du TP. La racine PKI utilise le NTP pendant son initialisation, puis passe hors ligne.

Utiliser **`infra` comme nœud de contrôle Ansible mutualisé**. Chaque stagiaire s’y connecte avec son compte nominatif et sa clé SSH. La Team PKI crée les groupes `team-pki`, `team-harbor`, `team-swarm` et `team-gitlab`. Chaque groupe dispose d’un répertoire Git sous `/srv/ansible/teams/`, modifiable par ses membres. Préparer également le dépôt distinct `/srv/ansible/deploiement/prod`, avec écriture réservée à la personne désignée par le formateur. Y déposer un README décrivant le point d’entrée de déploiement et ses paramètres.

Commencer par un inventaire et un playbook qui fonctionne sur une machine. Étendre ensuite aux autres hôtes. Garder les rôles partageables dans le dépôt de leur équipe. Utiliser Git local dès J1, puis pousser les dépôts vers GitLab quand il est prêt. Garder les clés privées et jetons hors Git. Installer la CA pour conserver la validation TLS.

## Déroulé proposé

| Jour | Résultat visé |
|---|---|
| J1 | Adresses validées, accès SSH et dépôts locaux sur infra |
| J2 | DNS et NTP utilisables, certificats disponibles, services en cours d’installation |
| J3 | Harbor, GitLab et Traefik accessibles en HTTPS. Premier test du pipeline |
| J4 | Une image issue du pipeline est déployée en dev depuis infra |
| J5 | Rejouer la livraison et présenter les preuves |

Chaque équipe remet son dépôt, un README avec les commandes utiles et une preuve du résultat attendu. Le déploiement dev se lance manuellement par Ansible depuis infra. Une fois la recette validée, le formateur peut proposer d’automatiser ce lancement ou d’ajouter une promotion manuelle.

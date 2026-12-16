# Team PKI — DNS, NTP et confiance TLS

**Objectif.** Les machines du TP trouvent les services par leur nom, utilisent la même source horaire et valident le certificat HTTPS.

## À réaliser

1. Sur `infra`, créer les comptes, groupes et dépôts prévus dans le cahier commun. Vérifier la connexion d’un membre de chaque équipe.
2. Configurer Bind9 avec la zone `devops.lab` et les entrées du plan. Tester au moins Harbor, GitLab et l’application depuis un poste.
3. Configurer Chrony. `infra` utilise `10.99.99.254` comme source et toutes les autres machines du TP utilisent `10.2.1.20`. Utiliser cette source sur la racine au bootstrap, puis déconnecter la VM. Les conteneurs suivent l’horloge de leurs hôtes.
4. Mettre en place une CA racine hors ligne et une CA intermédiaire. Émettre **un seul certificat serveur** avec les SAN `devops.lab` et `*.devops.lab`. Utiliser des clés EC P-384 (`secp384r1`) et des signatures ECDSA avec SHA-384. Distribuer la chaîne serveur et sa clé commune à Harbor, GitLab et Traefik via un canal protégé. Conserver les clés de CA sur les VM PKI.
5. Livrer le rôle Ansible `trust_ca`. Il installe la racine publique sur Debian dans `/usr/local/share/ca-certificates/` et met à jour le magasin de confiance si nécessaire. Sur les hôtes Docker, il configure aussi la confiance du registre dans `/etc/docker/certs.d/harbor.devops.lab/ca.crt`. Joindre un exemple d’appel. Les conteneurs qui vérifient le TLS, notamment les jobs CI, ont besoin de la racine dans leur propre magasin.

## À montrer

Un `dig` pour un nom du TP, `chronyc sources -v` sur infra et un client, puis un accès HTTPS ou un `docker login` après application du rôle de confiance. Comparer les sources Chrony avec le plan pour chaque machine.

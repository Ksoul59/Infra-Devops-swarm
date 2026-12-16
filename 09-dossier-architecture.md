# Dossier d’architecture — Référence commune

## Schéma adressé

```mermaid
flowchart TB
  U["11 stagiaires<br/>5 postes hors Swarm : 10.2.1.36–40"]
  N["NTP amont<br/>10.99.99.254:123/UDP"]
  subgraph PVE["Proxmox · 6 VM Debian"]
    F["infra · 10.2.1.20<br/>DNS :53 · NTP :123 · Ansible/SSH :22"]
    R["pki-root · 10.2.1.25 au bootstrap<br/>CA hors ligne ensuite"]
    I["pki-intermediate · 10.2.1.21<br/>CA émettrice · SSH :22"]
    H["harbor · 10.2.1.22:443"]
    G["gitlab · 10.2.1.23:443"]
    B["runner01 · 10.2.1.24"]
    R -.->|signe la CA| I
    B -->|GitLab HTTPS| G
    B -->|push OCI| H
  end
  subgraph SW["Docker Swarm · 6 PC Linux"]
    M["Managers 01–03<br/>10.2.1.30–32 · contrôle :2377"]
    W["Workers 01–03<br/>10.2.1.33–35"]
    T["Traefik sur un worker<br/>80/443 via ingress"]
    A["Application dev<br/>HTTP :8000 sur son overlay"]
    M --- W
    W --- T
    T --> A
  end
  U -->|SSH nominatif :22| F
  U -->|HTTPS :443| H
  U -->|HTTPS :443| G
  U -->|HTTP/HTTPS :80/443| T
  F -->|NTP amont :123/UDP| N
  F -->|Ansible SSH :22| M
  F -->|Ansible SSH :22| W
  SW -->|DNS :53 et NTP :123| F
  SW -->|pull OCI :443| H
```

## Plan d’adressage et configuration des machines

Les adresses `10.2.1.20` à `10.2.1.40` sont réservées au TP. Les attributions ci-dessous sont fixes. Les adresses `.26` à `.29` restent libres. Le formateur confirme en J1 le préfixe, la passerelle, le ou les VLAN, l’amont DNS et le routage vers `10.99.99.254`. Reporter ces paramètres dans `10-parametres-communs.yml`. Utiliser des adresses statiques ou des réservations DHCP.

| Hôte (FQDN) | IPv4 | Services et ports entrants | Équipe responsable |
|---|---|---|---|
| `infra.devops.lab` | 10.2.1.20 | Bind9 TCP/UDP 53, Chrony UDP 123, SSH TCP 22, contrôle Ansible et dépôts Git locaux | Team PKI |
| `pki.devops.lab` | 10.2.1.21 | CA intermédiaire OpenSSL, SSH TCP 22 depuis infra | Team PKI |
| `harbor.devops.lab` | 10.2.1.22 | Harbor HTTPS TCP 443, SSH TCP 22 depuis infra | Team Harbor |
| `gitlab.devops.lab` | 10.2.1.23 | GitLab CE et Git HTTPS TCP 443, SSH TCP 22 depuis infra | Team GitLab |
| `runner01.devops.lab` | 10.2.1.24 | Runner Docker, SSH TCP 22 depuis infra. Les jobs sont récupérés via GitLab sur TCP 443 | Team GitLab |
| `root-ca.devops.lab` | 10.2.1.25 au bootstrap | CA racine OpenSSL, administration par console, réseau déconnecté après initialisation | Team PKI |
| `swarm-manager01.devops.lab` | 10.2.1.30 | SSH, contrôle Swarm, réseau inter-nœuds et ingress¹ | Team Swarm |
| `swarm-manager02.devops.lab` | 10.2.1.31 | SSH, contrôle Swarm, réseau inter-nœuds et ingress¹ | Team Swarm |
| `swarm-manager03.devops.lab` | 10.2.1.32 | SSH, contrôle Swarm, réseau inter-nœuds et ingress¹ | Team Swarm |
| `swarm-worker01.devops.lab` | 10.2.1.33 | SSH, réseau inter-nœuds, Hôte prévu pour les tâches Traefik et applicatives¹ | Team Swarm |
| `swarm-worker02.devops.lab` | 10.2.1.34 | SSH, réseau inter-nœuds, Hôte prévu pour les tâches Traefik et applicatives¹ | Team Swarm |
| `swarm-worker03.devops.lab` | 10.2.1.35 | SSH, réseau inter-nœuds, Hôte prévu pour les tâches Traefik et applicatives¹ | Team Swarm |
| `poste01.devops.lab` à `poste05.devops.lab` | 10.2.1.36 à 10.2.1.40, dans l’ordre | Postes clients hors Swarm | Stagiaires concernés |

¹ SSH TCP 22 depuis infra, contrôle TCP 2377 sur les managers, TCP/UDP 7946 et UDP 4789 entre les six nœuds. TCP 80/443 est publié via le routing mesh sur les six nœuds. L’entrée DNS applicative cible les trois workers.

Sizing VM indicatif à valider sur Proxmox, en vCPU / Go RAM / Go disque : racine 1/1/10, intermédiaire 2/2/20, infra 2/2/30, Harbor 4/8/100, GitLab 4/8/100, runner 4/8/60. Total 17 vCPU, 29 Go de RAM et 320 Go de disque. Commencer avec un job CI simultané.

## DNS, NTP et flux

Configurer le résolveur `10.2.1.20` sur les clients et les enregistrements A des hôtes du tableau dans Bind9. `dns.devops.lab` et `ntp.devops.lab` pointent également vers `10.2.1.20`. Le nom `app-dev.devops.lab` possède les trois enregistrements A `10.2.1.33`, `10.2.1.34` et `10.2.1.35`. Une panne de worker peut nécessiter un nouvel essai du client sur une autre adresse.

Configurer Chrony avec `server 10.99.99.254 iburst` sur `infra` et `server 10.2.1.20 iburst` sur chaque autre machine du TP, y compris les postes hors Swarm et la racine pendant son initialisation. Remplacer les pools NTP par défaut. Les conteneurs utilisent l’horloge de leur hôte. Les hyperviseurs Proxmox gardent leur configuration institutionnelle.

| Source | Destination | Protocole/port | Usage |
|---|---|---|---|
| Machines du TP et conteneurs concernés | 10.2.1.20 | TCP/UDP 53 | DNS |
| Machines du TP | 10.2.1.20 | UDP 123 | NTP |
| 10.2.1.20 | DNS amont validé J1 | TCP/UDP 53 | Résolution externe |
| 10.2.1.20 | 10.99.99.254 | UDP 123 | NTP amont |
| Clients, Runner, Swarm | 10.2.1.22 | TCP 443 | Harbor |
| Clients et Runner | 10.2.1.23 | TCP 443 | GitLab |
| Clients du TP | Swarm (DNS vers 10.2.1.33–35) | TCP 80, 443 | Applications et redirection HTTPS |
| Stagiaires | 10.2.1.20 | TCP 22 | Accès nominatifs et contrôle Ansible |
| 10.2.1.20 | Cibles Ansible | TCP 22 | Administration et déploiement |
| Six nœuds Swarm | Managers 10.2.1.30–32 | TCP 2377 | Contrôle Swarm |
| Six nœuds Swarm | Six nœuds Swarm | TCP/UDP 7946, UDP 4789 | Découverte et overlay |
| Machines concernées | Internet autorisé | TCP 443, TCP 80 si requis | Paquets et images |

Limiter les flux au réseau autorisé du TP. L’administration Swarm s’effectue par SSH depuis infra.

## Application de la recette

| Stack | Réseau overlay partagé avec Traefik | Backend HTTP | Réplicas | URL |
|---|---|---|---:|---|
| app-dev | `app-dev_net` · 172.30.21.0/24 | `demo-dev:8000` | 1 | https://app-dev.devops.lab |

Vérifier que le réseau overlay est libre dans la salle. Créer `app-dev_net` puis le déclarer comme réseau externe dans les stacks Traefik et app-dev. Le port 8000 reste interne au cluster.

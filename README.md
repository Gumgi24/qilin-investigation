# QILIN Investigation — Portail documentaire NovaCorp

Application web Flask simulant un portail documentaire corporate fictif pour un jeu d'enquête technique en français.
Durée de jeu estimée : **25 minutes**.

---

## Contexte narratif

Vous accédez au portail documentaire de **NovaCorp**, une corporation sino-orbitale spécialisée
en IA stratégique, calcul quantique et infrastructures spatiales.

Le programme **QILIN-7** est une infrastructure orbitale de calcul quantique.
Certains flux de télémétrie semblent présenter des anomalies inexpliquées.
Une entité nommée `MÈRE-NOVA` est mentionnée, puis niée.

Votre mission : analyser la documentation publique disponible et identifier un relais externe actif.

---

## Routes principales

| Route | Description |
|---|---|
| `/` | Portail documentaire principal |
| `/audit` | Rapport d'audit public QILIN-7 |
| `/annexes/architecture` | Annexe I — Architecture du nœud orbital |
| `/annexes/synchronisation` | Annexe II — Synchronisation quantique |
| `/annexes/relais` | Annexe III — Convention des relais externes |
| `/robots.txt` | Politique d'indexation NovaCorp |
| `/telemetrie/qilin-7.log` | Flux de télémétrie brut (accès restreint) |
| `/liaison` | Diagnostic de liaison externe (validation) |

---

## Installation locale (macOS)

### Prérequis

- Python 3.10 ou supérieur
- `git`

### Démarrage rapide

```bash
git clone <url-du-repo> qilin-investigation
cd qilin-investigation

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt

flask --app app run --debug --port 8010
```

Ouvrir dans un navigateur : [http://127.0.0.1:8010](http://127.0.0.1:8010)

---

## Lancement en production (Gunicorn)

```bash
source venv/bin/activate
gunicorn app:app --bind 127.0.0.1:8010 --workers 2
```

---

## Déploiement sur VPS Ubuntu

### 1. Préparer le serveur

```bash
sudo apt update && sudo apt install -y python3 python3-venv python3-pip git
```

### 2. Cloner le repository

```bash
cd /opt
sudo git clone <url-du-repo> qilin-investigation
sudo chown -R www-data:www-data /opt/qilin-investigation
```

### 3. Créer le venv et installer les dépendances

```bash
cd /opt/qilin-investigation
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4. Tester Gunicorn manuellement

```bash
gunicorn app:app --bind 127.0.0.1:8010 --workers 2
```

### 5. Installer le service systemd

```bash
sudo cp deploy/qilin-investigation.service /etc/systemd/system/qilin-investigation.service
# Éditer le fichier si nécessaire (User, WorkingDirectory, port)
sudo systemctl daemon-reload
sudo systemctl enable qilin-investigation
sudo systemctl start qilin-investigation
sudo systemctl status qilin-investigation
```

---

## Cloudflare Tunnel

Cette application est conçue pour être exposée via **Cloudflare Tunnel** (cloudflared),
sans ouvrir de port public sur le VPS.

### Prérequis

- Un compte Cloudflare avec un domaine configuré
- Un tunnel Cloudflare déjà créé (`cloudflared tunnel create <nom>`)

### Configuration

Copier et adapter l'exemple fourni :

```bash
cp deploy/cloudflared-config.example.yml /etc/cloudflared/config.yml
# Remplacer <TUNNEL_UUID> par l'UUID de votre tunnel
```

Exemple de configuration (`config.yml`) :

```yaml
tunnel: <TUNNEL_UUID>
credentials-file: /etc/cloudflared/<TUNNEL_UUID>.json

ingress:
  - hostname: qilin.novacorporation.cc
    service: http://127.0.0.1:8010

  - hostname: lak3r4-qilin.novacorporation.cc
    service: http://127.0.0.1:8020

  - service: http_status:404
```

> Le second hostname (`lak3r4-qilin.novacorporation.cc`) est un placeholder pour la
> deuxième partie du jeu, à déployer séparément sur le port 8020.

### Lancer le tunnel

```bash
cloudflared tunnel run <nom-du-tunnel>
```

Ou l'installer comme service :

```bash
sudo cloudflared service install
sudo systemctl start cloudflared
```

---

## Structure du projet

```
qilin-investigation/
├── app.py                          # Application Flask
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   ├── base.html                   # Template de base (navbar, footer)
│   ├── index.html                  # Page d'accueil
│   ├── audit.html                  # Rapport d'audit
│   ├── architecture.html           # Annexe I
│   ├── synchronisation.html        # Annexe II
│   ├── relais.html                 # Annexe III
│   └── liaison.html                # Formulaire de validation
├── static/
│   ├── css/style.css
│   └── js/main.js
├── deploy/
│   ├── cloudflared-config.example.yml
│   ├── qilin-investigation.service
│   └── gunicorn-start.example.sh
└── docs/
    └── ORGANIZER_GUIDE.md          # Guide complet avec solution (NE PAS PARTAGER)
```

---

## Notes

- Aucune base de données requise.
- Aucune authentification.
- Aucune clé API ni secret.
- Fonctionne entièrement hors ligne (sauf Cloudflare Tunnel pour l'exposition publique).
- Design : portail corporate futuriste noir/blanc, adapté mobile et desktop.

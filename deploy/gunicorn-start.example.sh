#!/bin/bash
# Lancement manuel de l'application avec Gunicorn.
# Adapter le chemin et le port si nécessaire.

cd /opt/qilin-investigation
source venv/bin/activate
exec gunicorn app:app --bind 127.0.0.1:8010 --workers 2

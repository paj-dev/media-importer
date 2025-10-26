#!/bin/bash

# Script de lancement rapide

# Activer l'environnement virtuel
source venv/bin/activate

# Exécuter l'application avec les arguments passés
python app/main.py "$@"

# Désactiver l'environnement
deactivate
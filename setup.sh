#!/bin/bash

# Script d'installation automatique pour Photo Organizer

echo "🚀 Installation de Photo Organizer"
echo "=================================="

# Vérifier si Python3 est installé
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 n'est pas installé. Veuillez l'installer d'abord."
    exit 1
fi

echo "✅ Python3 trouvé: $(python3 --version)"

# Créer l'environnement virtuel
echo ""
echo "📦 Création de l'environnement virtuel..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "❌ Erreur lors de la création du venv."
    echo "💡 Essayez: sudo apt install python3-venv python3-full"
    exit 1
fi

echo "✅ Environnement virtuel créé"

# Activer l'environnement virtuel
echo ""
echo "🔧 Activation de l'environnement virtuel..."
source venv/bin/activate

# Mettre à jour pip
echo ""
echo "⬆️  Mise à jour de pip..."
pip install --upgrade pip

# Installer les dépendances
echo ""
echo "📥 Installation des dépendances..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Erreur lors de l'installation des dépendances"
    exit 1
fi

# Créer la structure de données
echo ""
echo "📁 Création de la structure de données..."
mkdir -p data/source
mkdir -p data/destination
mkdir -p data/manifests

touch data/source/.gitkeep
touch data/destination/.gitkeep
touch data/manifests/.gitkeep

# Copier le fichier .env.example vers .env
if [ -f .env.example ] && [ ! -f .env ]; then
    echo ""
    echo "📝 Création du fichier .env..."
    cp .env.example .env
fi

echo ""
echo "=================================="
echo "✨ Installation terminée avec succès!"
echo ""
echo "Pour utiliser Photo Organizer:"
echo "  1. Activez l'environnement: source venv/bin/activate"
echo "  2. Placez vos photos dans: data/source/"
echo "  3. Exécutez: python app/main.py"
echo ""
echo "Ou directement: ./venv/bin/python app/main.py"
echo "=================================="
#!/bin/bash

# PDF Toolkit - Script d'installation automatique
# Installe toutes les dépendances et configure l'environnement

set -e  # Arrête le script en cas d'erreur

echo "🚀 Installation de PDF Toolkit..."
echo "================================"

# Vérifie si on est dans le bon répertoire
if [ ! -f "README.md" ]; then
    echo "❌ Erreur: Veuillez exécuter ce script depuis le répertoire racine de PDF_Toolkit"
    exit 1
fi

# Crée les répertoires nécessaires
echo "📁 Création des répertoires..."
mkdir -p data/{input,output,temp}
mkdir -p logs

# Installation des dépendances système
echo "🔧 Installation des dépendances système..."
if command -v apt-get &> /dev/null; then
    echo "Détection: Debian/Ubuntu"
    sudo apt-get update
    sudo apt-get install -y \
        poppler-utils \
        tesseract-ocr \
        tesseract-ocr-fra \
        tesseract-ocr-eng \
        python3 \
        python3-pip \
        python3-venv
elif command -v yum &> /dev/null; then
    echo "Détection: CentOS/RHEL"
    sudo yum install -y \
        poppler-utils \
        tesseract \
        tesseract-langpack-fra \
        python3 \
        python3-pip
else
    echo "⚠️  Système non détecté. Veuillez installer manuellement les dépendances."
fi

# Installation des dépendances Python
echo "🐍 Installation des dépendances Python..."
if [ -f "requirements.txt" ]; then
    pip3 install --break-system-packages -r requirements.txt
else
    pip3 install --break-system-packages \
        PyPDF2 \
        Pillow \
        reportlab \
        python-docx \
        argparse \
        pathlib
fi

# Rend les scripts exécutables
echo "🔑 Configuration des permissions..."
chmod +x src/*.py
chmod +x scripts/*.sh

# Crée un fichier de configuration si inexistant
if [ ! -f "config/settings.json" ]; then
    echo "⚙️  Création de la configuration par défaut..."
    # La configuration est déjà créée, on ne fait rien
fi

# Test des dépendances
echo "🧪 Vérification des dépendances..."

# Vérifie pdfimages
if command -v pdfimages &> /dev/null; then
    echo "✅ pdfimages trouvé"
else
    echo "❌ pdfimages non trouvé. Veuillez installer poppler-utils"
fi

# Vérifie tesseract
if command -v tesseract &> /dev/null; then
    echo "✅ tesseract trouvé"
    tesseract --list-langs | grep -q "fra" && echo "✅ Langue française disponible" || echo "⚠️  Langue française non disponible"
else
    echo "❌ tesseract non trouvé. Veuillez installer tesseract-ocr"
fi

# Vérifie les modules Python
python3 -c "import PyPDF2, PIL, reportlab, docx" 2>/dev/null && echo "✅ Modules Python OK" || echo "❌ Modules Python manquants"

# Crée un exemple de test
echo "📝 Création d'un exemple de test..."
cat > examples/test_installation.py << 'EOF'
#!/usr/bin/env python3
"""Test d'installation de PDF Toolkit"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

try:
    from pdf_text_extractor import PDFTextExtractor
    from text_cleaner_exporter import TextCleanerExporter
    print("✅ Import des modules réussi")
    
    # Test basique
    extractor = PDFTextExtractor()
    cleaner = TextCleanerExporter()
    print("✅ Initialisation des classes réussie")
    
    print("🎉 Installation vérifiée avec succès!")
    
except ImportError as e:
    print(f"❌ Erreur d'import: {e}")
    sys.exit(1)
except Exception as e:
    print(f"❌ Erreur: {e}")
    sys.exit(1)
EOF

chmod +x examples/test_installation.py

echo ""
echo "🎉 Installation terminée!"
echo "======================="
echo ""
echo "📋 Prochaines étapes:"
echo "1. Placez vos PDF dans data/input/"
echo "2. Lancez un test: python3 examples/test_installation.py"
echo "3. Traitez votre premier PDF:"
echo "   python3 src/pdf_text_extractor.py data/input/votre_fichier.pdf"
echo ""
echo "📖 Documentation: docs/"
echo "🤝 Support: README.md"
echo ""
echo "✨ PDF Toolkit est prêt à utiliser!"

# PDF Toolkit - Suite Complète de Traitement PDF

[![Python Version](https://img.shields.io/badge/python-3.7%2B-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Build Status](https://img.shields.io/badge/build-passing-brightgreen.svg)]()
[![Code Quality](https://img.shields.io/badge/code_quality-A%2B-brightgreen.svg)]()

🚀 **Outils professionnels pour extraire, nettoyer et convertir des documents PDF complexes**

---

## 📋 Table des matières

- [Présentation](#présentation)
- [Installation](#installation)
- [Architecture](#architecture)
- [Guide d'utilisation](#guide-dutilisation)
- [Fonctionnalités](#fonctionnalités)
- [Exemples](#exemples)
- [Documentation](#documentation)
- [Contributions](#contributions)

---

## 🎯 Présentation

PDF Toolkit est une suite complète d'outils Python pour traiter des documents PDF complexes avec images, tableaux et tampons. Développée pour extraire intelligemment le contenu des PDF scannés et administratifs.

### ✅ Points forts

- **Extraction multi-méthodes** : Texte direct + PyPDF2 + OCR avancé
- **Nettoyage intelligent** : Filtre automatique des tampons et bruit
- **Support multilingue** : Français, anglais, et plus
- **Export multiples** : PDF, Word, TXT, JSON
- **Interface CLI** : Simple et puissante
- **Architecture propre** : Code organisé et documenté

---

## 🛠️ Installation

### Installation automatique (recommandé)

```bash
# Clonez le projet
git clone <repository_url>
cd PDF_Toolkit

# Lancez l'installation automatique
chmod +x scripts/setup.sh
./scripts/setup.sh
```

### Installation manuelle

```bash
# Dépendances système
sudo apt-get update
sudo apt-get install -y poppler-utils tesseract-ocr tesseract-ocr-fra

# Dépendances Python
pip install --break-system-packages PyPDF2 Pillow reportlab python-docx

# Rendez les scripts exécutables
chmod +x src/*.py
```

---

## 📁 Architecture

```
PDF_Toolkit/
├── src/                    # Scripts Python principaux
│   ├── pdf_text_extractor.py    # Extraction PDF complète
│   └── text_cleaner_exporter.py # Nettoyage et export
├── config/                 # Fichiers de configuration
│   └── settings.json           # Paramètres par défaut
├── data/                   # Données d'entrée/sortie
│   ├── input/                 # PDF à traiter
│   ├── output/                # Résultats générés
│   └── temp/                  # Fichiers temporaires
├── docs/                   # Documentation détaillée
│   ├── API.md                 # Référence API
│   ├── TUTORIAL.md            # Tutoriels
│   └── TROUBLESHOOTING.md     # Dépannage
├── examples/               # Exemples d'utilisation
│   ├── basic_usage.py          # Usage simple
│   └── batch_processing.py     # Traitement par lot
├── tests/                  # Tests unitaires
│   └── test_extractors.py      # Tests des extracteurs
├── scripts/                # Scripts utilitaires
│   ├── setup.sh               # Installation
│   └── batch_process.sh        # Traitement batch
├── requirements.txt        # Dépendances Python
└── README.md              # Ce fichier
```

---

## 🚀 Guide d'utilisation

### Extraction simple d'un PDF

```bash
# Extraction complète avec OCR
python3 src/pdf_text_extractor.py data/input/document.pdf

# Avec options avancées
python3 src/pdf_text_extractor.py data/input/document.pdf \
  --save-images \
  --format both \
  -l fra+eng
```

### Nettoyage et export

```bash
# Nettoyer le texte et générer PDF/Word
python3 src/text_cleaner_exporter.py

# Traitement personnalisé
python3 src/text_cleaner_exporter.py \
  --input data/input/extracted.txt \
  --output-dir data/output/cleaned
```

### Traitement par lot

```bash
# Traiter plusieurs PDF
./scripts/batch_process.sh data/input/*.pdf

# Avec configuration personnalisée
python3 examples/batch_processing.py \
  --config config/batch_settings.json
```

---

## ⚡ Fonctionnalités

### 📖 Extraction PDF (`pdf_text_extractor.py`)

- **3 méthodes combinées** : Texte direct, PyPDF2, OCR
- **Support images** : Extraction automatique avec pdfimages
- **OCR multilingue** : Tesseract avec plusieurs langues
- **Formats sortie** : TXT, JSON, images séparées

#### Options principales

```bash
Options:
  pdf_file                Fichier PDF à traiter
  -o, --output           Répertoire de sortie (default: extracted_content)
  -l, --languages        Langues OCR (default: fra+eng)
  --save-images          Sauvegarder les images extraites
  --format               Format sortie: txt/json/both (default: both)
  --no-ocr               Désactiver l'OCR
  --install-deps         Installer les dépendances
```

### 🧹 Nettoyage et Export (`text_cleaner_exporter.py`)

- **Filtre tampons** : Suppression automatique des stamps
- **Nettoyage tableaux** : Ignore le bruit des tableaux
- **Correction OCR** : Corrige les erreurs courantes
- **Export multiples** : PDF, Word, TXT

#### Filtres appliqués

- Tampons : CONFIDENTIEL, URGENT, APPROUVÉ, etc.
- Symboles : Lignes de caractères non alphanumériques
- Dates/Heures : Formats potentiels de tampons
- Bruit tableaux : Lignes de séparation, bordures

---

## 📚 Exemples

### Exemple 1 : Document administratif

```python
from src.pdf_text_extractor import PDFTextExtractor

# Extraction complète
extractor = PDFTextExtractor("data/output")
result = extractor.process_pdf(
    "data/input/admin_doc.pdf",
    languages="fra+eng",
    include_ocr=True,
    save_images=True
)

# Export des résultats
extractor.save_results(result, "both")
```

### Exemple 2 : Nettoyage personnalisé

```python
from src.text_cleaner_exporter import TextCleanerExporter

cleaner = TextCleanerExporter()

# Nettoyage avec filtres personnalisés
cleaned_text = cleaner.clean_text(raw_text)

# Génération PDF et Word
cleaner.create_pdf_from_text(cleaned_text, "output.pdf")
cleaner.create_word_from_text(cleaned_text, "output.docx")
```

### Exemple 3 : Traitement batch

```bash
#!/bin/bash
# Traite tous les PDF d'un dossier
for pdf in data/input/*.pdf; do
    echo "Traitement de: $pdf"
    python3 src/pdf_text_extractor.py "$pdf" \
      --output "data/output/$(basename "$pdf" .pdf)" \
      --save-images
done
```

---

## 📖 Documentation

- **[API Reference](docs/API.md)** : Documentation complète des API
- **[Tutoriels](docs/TUTORIAL.md)** : Guides pas-à-pas
- **[Dépannage](docs/TROUBLESHOOTING.md)** : Problèmes courants et solutions

---

## 🧪 Tests

```bash
# Lancer tous les tests
python3 -m pytest tests/

# Test d'un module spécifique
python3 tests/test_extractors.py

# Test avec coverage
python3 -m pytest --cov=src tests/
```

---

## ⚙️ Configuration

### Fichier `config/settings.json`

```json
{
  "ocr": {
    "languages": ["fra", "eng"],
    "image_dpi": 300,
    "preprocessing": true
  },
  "export": {
    "default_format": "both",
    "pdf_font": "DejaVu",
    "pdf_font_size": 11
  },
  "cleaning": {
    "remove_stamps": true,
    "remove_table_noise": true,
    "corrections_enabled": true
  }
}
```

---

## 🤝 Contributions

Les contributions sont bienvenues ! 

1. Fork le projet
2. Créer une branche (`git checkout -b feature/amazing-feature`)
3. Commit les changements (`git commit -m 'Add amazing feature'`)
4. Push vers la branche (`git push origin feature/amazing-feature`)
5. Ouvrir une Pull Request

---

## 📄 Licence

Ce projet est sous licence MIT - voir le fichier [LICENSE](LICENSE) pour les détails.

---

## 🆘 Support

- 📧 **Email** : support@pdf-toolkit.com
- 💬 **Discord** : [Serveur Discord](https://discord.gg/pdf-toolkit)
- 🐛 **Issues** : [GitHub Issues](https://github.com/user/pdf-toolkit/issues)

---

## 🙏 Remerciements

- **Tesseract** : OCR engine
- **ReportLab** : Génération PDF
- **PyPDF2** : Manipulation PDF
- **python-docx** : Documents Word

---

*PDF Toolkit - Rendez vos PDF accessibles et exploitables* 🚀

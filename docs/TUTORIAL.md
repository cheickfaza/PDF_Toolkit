# Tutoriels PDF Toolkit

## Table des matières

- [Installation](#installation)
- [Premiers pas](#premiers-pas)
- [Extraction avancée](#extraction-avancée)
- [Nettoyage personnalisé](#nettoyage-personnalisé)
- [Traitement par lot](#traitement-par-lot)
- [Dépannage](#dépannage)

---

## Installation

### Installation automatique

```bash
# Clonez ou téléchargez PDF_Toolkit
cd PDF_Toolkit

# Lancez le script d'installation
./scripts/setup.sh
```

Le script va:
- ✅ Créer les répertoires nécessaires
- ✅ Installer les dépendances système
- ✅ Installer les modules Python
- ✅ Configurer les permissions
- ✅ Vérifier l'installation

### Installation manuelle

```bash
# Dépendances système
sudo apt-get install poppler-utils tesseract-ocr tesseract-ocr-fra

# Modules Python
pip install --break-system-packages PyPDF2 Pillow reportlab python-docx

# Permissions
chmod +x src/*.py scripts/*.sh
```

---

## Premiers pas

### Test d'installation

```bash
python3 examples/test_installation.py
```

### Votre premier traitement

1. **Placez un PDF dans le dossier d'entrée:**
   ```bash
   cp votre_document.pdf data/input/
   ```

2. **Lancez l'exemple simple:**
   ```bash
   python3 examples/basic_usage.py
   ```

3. **Vérifiez les résultats:**
   ```bash
   ls data/output/example/
   ```

### Utilisation directe en ligne de commande

```bash
# Extraction simple
python3 src/pdf_text_extractor.py data/input/document.pdf

# Extraction complète
python3 src/pdf_text_extractor.py data/input/document.pdf \
  --save-images \
  --format both \
  -l fra+eng
```

---

## Extraction avancée

### Options d'extraction

```python
from src.pdf_text_extractor import PDFTextExtractor

# Configuration avancée
extractor = PDFTextExtractor("custom_output")

# Traitement avec options spécifiques
result = extractor.process_pdf(
    "document.pdf",
    languages="fra+eng+spa",  # Multilingue
    include_ocr=True,         # OCR activé
    save_images=True          # Sauvegarder les images
)

# Analyse des résultats
print(f"Pages traitées: {len(result['pages'])}")
print(f"Caractères OCR: {len(result['ocr_text'])}")
print(f"Images extraites: {len(result['images'])}")
```

### Gestion des erreurs

```python
try:
    result = extractor.process_pdf("document.pdf")
except FileNotFoundError:
    print("❌ Fichier PDF non trouvé")
except ImportError as e:
    print(f"❌ Dépendance manquante: {e}")
except Exception as e:
    print(f"❌ Erreur de traitement: {e}")
```

### Extraction par méthode spécifique

```python
# Seulement le texte direct
direct_text = extractor.extract_text_direct("document.pdf")

# Seulement avec PyPDF2
pypdf2_text = extractor.extract_with_pypdf2("document.pdf")

# Extraction d'images seulement
images = extractor.extract_images_from_pdf("document.pdf")
for image in images:
    print(f"Image: {image}")
```

---

## Nettoyage personnalisé

### Filtres par défaut

Le nettoyeur supprime automatiquement:
- 🚫 Tampons (CONFIDENTIEL, URGENT, etc.)
- 🚫 Lignes de symboles (|||||, =====, etc.)
- 🚫 Dates/heures potentielles
- 🚫 Bruit des tableaux

### Nettoyage personnalisé

```python
from src.text_cleaner_exporter import TextCleanerExporter

cleaner = TextCleanerExporter()

# Nettoyage avec filtres personnalisés
raw_text = """CONFIDENTIEL
Document officiel
|||||||||||||
Nom: Jean Dupont
Date: 15/04/2026
=================
"""

cleaned = cleaner.clean_text(raw_text)
print(cleaned)
# Résultat: "Document officiel Nom: Jean Dupont"
```

### Export dans différents formats

```python
# Export PDF
cleaner.create_pdf_from_text(
    cleaned_text,
    "output/document_clean.pdf"
)

# Export Word
cleaner.create_word_from_text(
    cleaned_text,
    "output/document_clean.docx"
)

# Export TXT simple
with open("output/document_clean.txt", "w") as f:
    f.write(cleaned_text)
```

### Configuration des filtres

```python
# Personnalisez les filtres dans text_cleaner_exporter.py
self.stamp_patterns = [
    r'CONFIDENTIEL',
    r'URGENT',
    r'VOTRE_TAMPON_PERSONNALISÉ',
    # Ajoutez vos propres patterns
]
```

---

## Traitement par lot

### Traitement simple

```bash
# Traitez tous les PDF d'un dossier
python3 examples/batch_processing.py --input data/input --output data/output
```

### Traitement avancé

```python
from examples.batch_processing import BatchProcessor

# Configuration du processeur
processor = BatchProcessor(
    input_dir="data/input",
    output_dir="data/output/batch",
    max_workers=4  # Parallélisation
)

# Traitement avec pattern spécifique
processor.process_all("rapport_*.pdf")

# Le rapport est généré automatiquement
```

### Script shell pour traitement automatique

```bash
#!/bin/bash
# scripts/batch_process.sh

INPUT_DIR="data/input"
OUTPUT_DIR="data/output"

for pdf in "$INPUT_DIR"/*.pdf; do
    echo "Traitement de: $(basename "$pdf")"
    python3 src/pdf_text_extractor.py "$pdf" \
      --output "$OUTPUT_DIR/$(basename "$pdf" .pdf)" \
      --save-images \
      --format both
done

echo "✅ Traitement terminé"
```

---

## Cas d'usage spécifiques

### Documents administratifs

```python
# Optimisé pour documents avec tampons
extractor = PDFTextExtractor("admin_output")
result = extractor.process_pdf(
    "admin_doc.pdf",
    languages="fra",
    include_ocr=True
)

# Nettoyage agressif des tampons
cleaner = TextCleanerExporter()
cleaned = cleaner.clean_text(result['ocr_text'])
```

### Documents techniques

```python
# Optimisé pour documents techniques avec tableaux
extractor = PDFTextExtractor("tech_output")
result = extractor.process_pdf(
    "technical_doc.pdf",
    languages="fra+eng",
    include_ocr=True
)

# Nettoyage préservant la structure
cleaner = TextCleanerExporter()
# Modifiez les filtres pour préserver certains éléments
```

### Documents multilingues

```python
# Support de plusieurs langues
result = extractor.process_pdf(
    "multilang_doc.pdf",
    languages="fra+eng+spa+deu+ita",  # 5 langues
    include_ocr=True
)
```

---

## Dépannage

### Problèmes courants

#### ❌ "pdfimages non trouvé"

```bash
# Installation sous Debian/Ubuntu
sudo apt-get install poppler-utils

# Vérification
which pdfimages
```

#### ❌ "tesseract non trouvé"

```bash
# Installation
sudo apt-get install tesseract-ocr tesseract-ocr-fra

# Vérification
tesseract --list-langs
```

#### ❌ "Module Python manquant"

```bash
# Réinstallation
pip install --break-system-packages -r requirements.txt

# Vérification
python3 -c "import PyPDF2, PIL, reportlab, docx"
```

#### ❌ "Permission denied"

```bash
# Correction des permissions
chmod +x src/*.py
chmod +x scripts/*.sh
chmod +x examples/*.py
```

#### ❌ "Mémoire insuffisante"

```python
# Réduisez la taille maximale des fichiers
# Dans pdf_text_extractor.py, modifiez:
max_file_size_mb = 20  # Au lieu de 50
```

### Performance

#### Accélération du traitement

```python
# Désactivez l'OCR si inutile
result = extractor.process_pdf(
    "document.pdf",
    include_ocr=False  # Plus rapide
)
```

#### Traitement de gros fichiers

```python
# Divisez les gros documents
# Utilisez le traitement par page par page
```

### Qualité de l'OCR

#### Amélioration de la reconnaissance

```python
# Augmentez la résolution des images
# Dans l'extraction d'images, modifiez le DPI
image_dpi = 400  # Au lieu de 300
```

#### Correction des erreurs

```python
# Ajoutez vos propres corrections
# Dans text_cleaner_exporter.py:
corrections = {
    'lun': 'lun',
    'deI': 'de',
    'votre_erreur': 'correction',
}
```

---

## Astuces pro

### 1. Automatisation complète

```bash
# Créez un cron job pour traitement automatique
0 2 * * * /chemin/PDF_Toolkit/scripts/auto_process.sh
```

### 2. Intégration avec d'autres outils

```python
# Export vers des systèmes externes
import requests

def send_to_api(text):
    response = requests.post(
        "https://api.example.com/process",
        json={"text": text}
    )
    return response.json()

# Utilisation après nettoyage
cleaned_text = cleaner.clean_text(raw_text)
result = send_to_api(cleaned_text)
```

### 3. Monitoring et logs

```python
import logging

# Configuration du logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('pdf_toolkit.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
logger.info("Début du traitement")
```

---

## Ressources additionnelles

- [Documentation API complète](API.md)
- [Exemples de code](../examples/)
- [Configuration avancée](../config/settings.json)
- [Tests unitaires](../tests/)

---

## Support

Pour toute question ou problème:

1. 📖 Consultez ce tutoriel
2. 🔍 Vérifiez la [documentation API](API.md)
3. 🐛 Consultez le [guide de dépannage](TROUBLESHOOTING.md)
4. 💬 Créez une issue sur GitHub

---

*Bon traitement de PDF! 🚀*

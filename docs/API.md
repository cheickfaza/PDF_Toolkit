# API Reference - PDF Toolkit

## Table des matières

- [PDFTextExtractor](#pdftextextractor)
- [TextCleanerExporter](#textcleanerexporter)
- [BatchProcessor](#batchprocessor)

---

## PDFTextExtractor

Classe principale pour l'extraction de texte de documents PDF complexes.

### Constructeur

```python
PDFTextExtractor(output_dir: str = "extracted_content")
```

**Paramètres:**
- `output_dir` (str): Répertoire de sortie pour les fichiers extraits

### Méthodes

#### check_dependencies()

```python
check_dependencies() -> Dict[str, bool]
```

Vérifie les dépendances requises.

**Retourne:**
- `Dict[str, bool]`: Dictionnaire des dépendances et leur statut

#### install_dependencies()

```python
install_dependencies()
```

Installe automatiquement les dépendances manquantes.

#### extract_text_direct()

```python
extract_text_direct(pdf_path: str) -> str
```

Extrait le texte directement avec pdftotext.

**Paramètres:**
- `pdf_path` (str): Chemin vers le fichier PDF

**Retourne:**
- `str`: Texte extrait

#### extract_with_pypdf2()

```python
extract_with_pypdf2(pdf_path: str) -> str
```

Extrait le texte avec PyPDF2.

**Paramètres:**
- `pdf_path` (str): Chemin vers le fichier PDF

**Retourne:**
- `str`: Texte extrait

#### extract_images_from_pdf()

```python
extract_images_from_pdf(pdf_path: str) -> List[str]
```

Extrait les images du PDF avec pdfimages.

**Paramètres:**
- `pdf_path` (str): Chemin vers le fichier PDF

**Retourne:**
- `List[str]`: Liste des chemins des images extraites

#### ocr_image()

```python
ocr_image(image_path: str, languages: str = 'fra+eng') -> str
```

Effectue l'OCR sur une image avec Tesseract.

**Paramètres:**
- `image_path` (str): Chemin vers l'image
- `languages` (str): Langues OCR (ex: 'fra+eng')

**Retourne:**
- `str`: Texte reconnu par OCR

#### process_pdf()

```python
process_pdf(pdf_path: str, languages: str = 'fra+eng', 
           include_ocr: bool = True, save_images: bool = False) -> Dict
```

Traite un PDF complet et extrait tout le contenu.

**Paramètres:**
- `pdf_path` (str): Chemin vers le fichier PDF
- `languages` (str): Langues OCR (défaut: 'fra+eng')
- `include_ocr` (bool): Inclure l'OCR (défaut: True)
- `save_images` (bool): Sauvegarder les images (défaut: False)

**Retourne:**
- `Dict`: Résultat structuré avec tout le contenu extrait

**Structure du retour:**
```python
{
    'pdf_name': str,
    'direct_text': str,
    'pypdf2_text': str,
    'ocr_text': str,
    'pages': List[Dict],
    'images': List[str],
    'errors': List[str]
}
```

#### save_results()

```python
save_results(result: Dict, output_format: str = 'both')
```

Sauvegarde les résultats dans différents formats.

**Paramètres:**
- `result` (Dict): Résultat de process_pdf()
- `output_format` (str): Format de sortie ('txt', 'json', 'both')

#### extract_summary()

```python
extract_summary(result: Dict) -> str
```

Génère un résumé des résultats.

**Paramètres:**
- `result` (Dict): Résultat de process_pdf()

**Retourne:**
- `str`: Résumé formaté

---

## TextCleanerExporter

Classe pour nettoyer le texte extrait et générer des documents.

### Constructeur

```python
TextCleanerExporter()
```

### Méthodes

#### clean_text()

```python
clean_text(text: str) -> str
```

Nettoie le texte en ignorant les tampons et le bruit des tableaux.

**Paramètres:**
- `text` (str): Texte brut à nettoyer

**Retourne:**
- `str`: Texte nettoyé

#### clean_line()

```python
clean_line(line: str) -> str
```

Nettoie une ligne individuelle.

**Paramètres:**
- `line` (str): Ligne à nettoyer

**Retourne:**
- `str`: Ligne nettoyée

#### extract_from_file()

```python
extract_from_file(file_path: str) -> str
```

Extrait et nettoie le texte d'un fichier.

**Paramètres:**
- `file_path` (str): Chemin vers le fichier

**Retourne:**
- `str`: Texte nettoyé

#### create_clean_text_file()

```python
create_clean_text_file(input_path: str, output_path: str) -> str
```

Crée un fichier texte nettoyé.

**Paramètres:**
- `input_path` (str): Chemin du fichier d'entrée
- `output_path` (str): Chemin du fichier de sortie

**Retourne:**
- `str`: Texte nettoyé

#### create_pdf_from_text()

```python
create_pdf_from_text(text: str, output_path: str)
```

Crée un fichier PDF à partir du texte.

**Paramètres:**
- `text` (str): Texte à convertir
- `output_path` (str): Chemin du fichier PDF

#### create_word_from_text()

```python
create_word_from_text(text: str, output_path: str)
```

Crée un fichier Word à partir du texte.

**Paramètres:**
- `text` (str): Texte à convertir
- `output_path` (str): Chemin du fichier Word

---

## BatchProcessor

Classe pour traiter plusieurs PDF en parallèle.

### Constructeur

```python
BatchProcessor(input_dir: str = "data/input", 
              output_dir: str = "data/output/batch", 
              max_workers: int = 2)
```

**Paramètres:**
- `input_dir` (str): Répertoire d'entrée
- `output_dir` (str): Répertoire de sortie
- `max_workers` (int): Nombre de workers parallèles

### Méthodes

#### process_single_pdf()

```python
process_single_pdf(pdf_path: str) -> Dict
```

Traite un seul PDF.

**Paramètres:**
- `pdf_path` (str): Chemin vers le PDF

**Retourne:**
- `Dict`: Résultat du traitement

#### process_all()

```python
process_all(pattern: str = "*.pdf")
```

Traite tous les PDF correspondant au pattern.

**Paramètres:**
- `pattern` (str): Pattern des fichiers (défaut: "*.pdf")

#### generate_report()

```python
generate_report()
```

Génère un rapport de traitement.

---

## Exemples d'utilisation

### Extraction simple

```python
from src.pdf_text_extractor import PDFTextExtractor

# Création de l'extracteur
extractor = PDFTextExtractor("output")

# Traitement du PDF
result = extractor.process_pdf(
    "document.pdf",
    languages="fra+eng",
    include_ocr=True,
    save_images=True
)

# Sauvegarde
extractor.save_results(result, "both")
```

### Nettoyage et export

```python
from src.text_cleaner_exporter import TextCleanerExporter

cleaner = TextCleanerExporter()

# Nettoyage
cleaned_text = cleaner.clean_text(raw_text)

# Export PDF
cleaner.create_pdf_from_text(cleaned_text, "output.pdf")

# Export Word
cleaner.create_word_from_text(cleaned_text, "output.docx")
```

### Traitement par lot

```python
from src.examples.batch_processing import BatchProcessor

# Création du processeur
processor = BatchProcessor("input", "output", max_workers=4)

# Traitement de tous les PDF
processor.process_all("*.pdf")
```

---

## Configuration

Les paramètres peuvent être configurés via le fichier `config/settings.json`:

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

## Gestion des erreurs

Les classes lèvent des exceptions standards:

- `FileNotFoundError`: Fichier PDF non trouvé
- `ImportError`: Dépendances manquantes
- `ValueError`: Paramètres invalides
- `RuntimeError`: Erreur de traitement

Utilisez des blocs try/except pour gérer ces erreurs:

```python
try:
    extractor = PDFTextExtractor()
    result = extractor.process_pdf("document.pdf")
except FileNotFoundError:
    print("Fichier non trouvé")
except ImportError:
    print("Dépendances manquantes")
except Exception as e:
    print(f"Erreur: {e}")
```

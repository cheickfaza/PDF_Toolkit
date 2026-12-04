<div align="center">

# 🧰 PDF Toolkit

**La boîte à outils PDF gratuite et open-source — extrayez, nettoyez et convertissez vos PDF, même scannés.**

Extraction avec OCR • Nettoyage des tampons • Export PDF / Word / TXT / JSON • **100% hors ligne**

[**English**](README.md) | [Français]

[![CI](https://github.com/cheickfaza/PDF_Toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/cheickfaza/PDF_Toolkit/actions/workflows/ci.yml)
[![Télécharger EXE](https://img.shields.io/badge/t%C3%A9l%C3%A9charger-.exe-E5484D.svg)](https://github.com/cheickfaza/PDF_Toolkit/releases/latest)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Sponsor](https://img.shields.io/badge/Sponsor-%E2%9D%A4-db61a2.svg)](https://github.com/sponsors/cheickfaza)

</div>

---

## 💸 Arrêtez de payer pour vos PDF

La plupart des gens paient un abonnement mensuel pour des fonctionnalités qu'ils utilisent quelques fois par mois.
PDF Toolkit fait le travail **gratuitement, pour toujours, et entièrement hors ligne** — vos documents ne quittent jamais votre ordinateur.

| | PDF Toolkit | Adobe Acrobat Pro | Smallpdf | iLovePDF Premium |
|---|---|---|---|---|
| **Prix** | **Gratuit (MIT)** | ≈ 240 $/an | ≈ 96 $/an | ≈ 48 $/an |
| **OCR sur PDF scannés** | ✅ | ✅ | ✅ | ✅ |
| **Suppression tampons & bruit** | ✅ automatique | ❌ | ❌ | ❌ |
| **Export Word / TXT / JSON** | ✅ | ✅ | ✅ | Partiel |
| **Fonctionne hors ligne** | ✅ | ❌ (compte requis) | ❌ (web) | ❌ (web) |
| **Vos fichiers restent privés** | ✅ | ❌ cloud | ❌ cloud | ❌ cloud |
| **Traitement par lot** | ✅ | ✅ | Limité | ✅ |

*Prix approximatifs d'après les tarifs publics, susceptibles d'évoluer.*

---

## 🖥️ Application desktop — sans Python

Préférez une fenêtre simple plutôt qu'un terminal ? Téléchargez l'application Windows autonome :

<div align="center">

[![Télécharger PDF_Toolkit.exe](https://img.shields.io/badge/⬇_T%C3%A9l%C3%A9charger-PDF_Toolkit.exe-E5484D?style=for-the-badge)](https://github.com/cheickfaza/PDF_Toolkit/releases/latest)

<img src="docs/screenshot.svg" alt="Application desktop PDF Toolkit" width="720">

</div>

1. Rendez-vous sur la page [Releases](https://github.com/cheickfaza/PDF_Toolkit/releases/latest) et téléchargez `PDF_Toolkit-<version>-Windows-x64.exe`
2. Double-cliquez pour lancer — sans Python, sans installation
3. Si SmartScreen affiche un avertissement, cliquez **Plus d'infos → Exécuter quand même** (build open-source non signé)

Dans l'application : **Extraire le texte** (avec OCR), **Fusionner des PDF**, **Diviser un PDF** (page par page / plage / blocs de N pages), **Nettoyer & convertir** (TXT / PDF / Word), **Supprimer les métadonnées** — avec bascule français/anglais et une interface moderne en mode sombre.

---

## ✨ Fonctionnalités

- 🔍 **Trois méthodes d'extraction combinées** — `pdftotext` (avec mise en page), PyPDF2 et OCR Tesseract : même les documents scannés redeviennent lisibles
- 🧹 **Nettoyage intelligent** — supprime automatiquement les tampons (CONFIDENTIEL, URGENT, APPROUVÉ...), le bruit des tableaux, les dates/heures, et corrige les erreurs OCR courantes en français
- 🌍 **OCR multilingue** — français + anglais par défaut, tout pack de langue Tesseract fonctionne
- 📤 **Exports multiples** — TXT, JSON, PDF et Word (.docx)
- 🖥️ **CLI moderne** — `pdftoolkit extract`, `pdftoolkit clean`, `pdftoolkit info`
- 🐍 **API Python** — importez et utilisez dans vos propres scripts
- 🔒 **Confidentialité d'abord** — pas de compte, pas de cloud, pas d'upload. Tout s'exécute sur votre machine
- ⚖️ **Licence MIT** — gratuit pour usage personnel et commercial

---

## 🚀 Démarrage rapide

```bash
# Installation (sortie PyPI bientôt — pour l'instant, installez depuis GitHub)
pip install "git+https://github.com/cheickfaza/PDF_Toolkit.git"

# Dépendances système (Linux/Debian)
sudo apt-get install -y poppler-utils tesseract-ocr tesseract-ocr-fra
```

> **Windows / macOS :** installez [poppler](https://poppler.freedesktop.org/) et [tesseract](https://github.com/tesseract-ocr/tesseract) avec votre gestionnaire de paquets (`choco`, `brew`...). Linux est supporté d'emblée.

### Extraire un PDF (avec OCR)

```bash
pdftoolkit extract document.pdf              # Sortie TXT + JSON
pdftoolkit extract scan.pdf -l fra+eng       # Choisir les langues OCR
pdftoolkit extract doc.pdf --save-images     # Sauvegarder aussi les images
```

### Nettoyer le texte extrait et exporter

```bash
pdftoolkit clean extrait.txt                 # TXT + PDF + Word
pdftoolkit clean extrait.txt --formats txt,pdf
```

### Vérifier votre installation

```bash
pdftoolkit info
```

---

## 🐍 Utilisation comme bibliothèque Python

```python
from pdftoolkit import PDFTextExtractor, TextCleanerExporter

# 1. Extraire le texte d'un PDF
extractor = PDFTextExtractor("output")
result = extractor.process_pdf("document.pdf", languages="fra+eng")

# 2. Nettoyer et exporter en TXT, PDF et Word
cleaner = TextCleanerExporter()
cleaned = cleaner.clean_text(result["direct_text"])
cleaner.create_pdf_from_text(cleaned, "document_propre.pdf")
cleaner.create_word_from_text(cleaned, "document_propre.docx")
```

---

## ⚙️ Comment ça marche

```mermaid
flowchart LR
    A[📄 Fichier PDF] --> B[Extraction]
    B --> C[pdftotext]
    B --> D[PyPDF2]
    B --> E[OCR Tesseract]
    C --> F[🧹 Nettoyage intelligent]
    D --> F
    E --> F
    F --> G[TXT]
    F --> H[PDF]
    F --> I[Word]
    F --> J[JSON]
```

---

## 🗺️ Feuille de route

- [x] Extraction multi-méthodes avec OCR
- [x] Nettoyage intelligent des tampons et du bruit
- [x] Export TXT / JSON / PDF / Word
- [x] CLI unifiée (`pdftoolkit`)
- [x] CI avec tests automatisés
- [x] Application desktop Windows .exe (construite automatiquement, voir [Releases](https://github.com/cheickfaza/PDF_Toolkit/releases/latest))
- [x] Fusion et découpage de PDF (application desktop)
- [ ] Compression de PDF
- [ ] Ajout de filigranes (watermark)
- [ ] Interface web (locale, hors ligne)
- [ ] Publication sur PyPI (`pip install pdftoolkit`)
- [ ] Installateur macOS en un clic

💡 **Vous voulez aider ?** Choisissez un élément de la feuille de route — les [issues pour débutants](https://github.com/cheickfaza/PDF_Toolkit/issues?q=label%3A%22good+first+issue%22) sont étiquetées.

---

## ❓ FAQ

**C'est vraiment gratuit ? Où est le piège ?**
Aucun piège. Licence MIT : utilisez-le au travail, intégrez-le dans votre propre produit, etc. Si ça vous fait économiser de l'argent, une ⭐ ou un [sponsorship](https://github.com/sponsors/cheickfaza) fait vivre le projet.

**Quelle différence avec les autres bibliothèques PDF (pdfplumber, PyMuPDF...) ?**
Ce sont des bibliothèques pour développeurs. PDF Toolkit est un **pipeline complet** : extraction + OCR + nettoyage intelligent + export multi-formats, avec une CLI prête à l'emploi. Utilisable aussi comme bibliothèque.

**Mon PDF scanné donne un texte vide — pourquoi ?**
Vérifiez que Tesseract est installé avec le bon pack de langue (`tesseract-ocr-fra` pour le français). Lancez `pdftoolkit info` pour diagnostiquer.

**Mes données sont-elles en sécurité ?**
Oui. Rien n'est envoyé ailleurs : tout s'exécute localement sur votre machine.

---

## 🤝 Contribuer

Les contributions sont les bienvenues ! Voir [CONTRIBUTING.md](CONTRIBUTING.md). Idées :

- Améliorer les règles de nettoyage (ajoutez une langue !)
- Ajouter les modules fusion/découpage/compression
- Améliorer la documentation

## 📄 Licence

[MIT](LICENSE) — gratuit pour usage personnel et commercial.

## 🛟 Support

- 🐛 [Ouvrir une issue](https://github.com/cheickfaza/PDF_Toolkit/issues) pour les bugs et demandes de fonctionnalités
- ⭐ Ajoutez une étoile au dépôt si ça vous est utile — c'est ce qui le fait vivre

---

<div align="center">

**Si PDF Toolkit vous a fait économiser de l'argent, laissez une ⭐ — ça aide les autres à le découvrir.**

[↑ Retour en haut](#-pdf-toolkit)

</div>

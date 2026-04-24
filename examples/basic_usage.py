#!/usr/bin/env python3
"""
PDF Toolkit - Exemple d'utilisation simple
Démontre comment utiliser les outils pour traiter un PDF
"""

import sys
import os
from pathlib import Path

# Ajoute le répertoire src au path
sys.path.append(str(Path(__file__).parent.parent / 'src'))

from pdf_text_extractor import PDFTextExtractor
from text_cleaner_exporter import TextCleanerExporter

def main():
    """Exemple simple de traitement PDF"""
    
    # Configuration
    pdf_file = "data/input/example.pdf"
    output_dir = "data/output/example"
    
    print("🚀 PDF Toolkit - Exemple d'utilisation")
    print("=" * 50)
    
    # Vérifie si le fichier existe
    if not os.path.exists(pdf_file):
        print(f"❌ Fichier non trouvé: {pdf_file}")
        print("Placez un PDF dans data/input/ et modifiez la variable pdf_file")
        return
    
    # Étape 1: Extraction du PDF
    print("\n📖 Étape 1: Extraction du PDF...")
    extractor = PDFTextExtractor(output_dir)
    
    # Traite le PDF avec OCR
    result = extractor.process_pdf(
        pdf_file,
        languages="fra+eng",
        include_ocr=True,
        save_images=True
    )
    
    # Sauvegarde les résultats
    extractor.save_results(result, "both")
    print(f"✅ Extraction terminée: {output_dir}")
    
    # Affiche le résumé
    print(extractor.extract_summary(result))
    
    # Étape 2: Nettoyage et export
    print("\n🧹 Étape 2: Nettoyage et export...")
    cleaner = TextCleanerExporter()
    
    # Chemin vers le fichier extrait
    extracted_file = Path(output_dir) / f"{Path(pdf_file).stem}_extracted.txt"
    
    if extracted_file.exists():
        # Nettoie le texte
        cleaned_text = cleaner.create_clean_text_file(
            extracted_file,
            Path(output_dir) / f"{Path(pdf_file).stem}_cleaned.txt"
        )
        
        # Génère le PDF
        cleaner.create_pdf_from_text(
            cleaned_text,
            Path(output_dir) / f"{Path(pdf_file).stem}_cleaned.pdf"
        )
        
        # Génère le document Word
        cleaner.create_word_from_text(
            cleaned_text,
            Path(output_dir) / f"{Path(pdf_file).stem}_cleaned.docx"
        )
        
        print("✅ Nettoyage et export terminés")
    else:
        print("⚠️  Fichier extrait non trouvé, passez l'étape de nettoyage")
    
    print("\n🎉 Traitement terminé!")
    print(f"📁 Résultats dans: {output_dir}")

if __name__ == "__main__":
    main()

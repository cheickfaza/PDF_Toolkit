#!/usr/bin/env python3
"""
PDF Toolkit - Traitement par lot de plusieurs PDF
Traite automatiquement tous les PDF d'un répertoire
"""

import sys
import os
import glob
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import json

# Ajoute le répertoire src au path
sys.path.append(str(Path(__file__).parent.parent / 'src'))

from pdf_text_extractor import PDFTextExtractor
from text_cleaner_exporter import TextCleanerExporter

class BatchProcessor:
    """Traite plusieurs PDF en parallèle"""
    
    def __init__(self, input_dir="data/input", output_dir="data/output/batch", max_workers=2):
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.max_workers = max_workers
        self.results = []
        
        # Crée les répertoires
        self.input_dir.mkdir(exist_ok=True)
        self.output_dir.mkdir(exist_ok=True)
    
    def process_single_pdf(self, pdf_path):
        """Traite un seul PDF"""
        try:
            pdf_name = Path(pdf_path).stem
            pdf_output_dir = self.output_dir / pdf_name
            
            print(f"📖 Traitement de: {pdf_name}")
            
            # Extraction
            extractor = PDFTextExtractor(pdf_output_dir)
            result = extractor.process_pdf(
                pdf_path,
                languages="fra+eng",
                include_ocr=True,
                save_images=True
            )
            
            # Sauvegarde
            extractor.save_results(result, "both")
            
            # Nettoyage et export
            cleaner = TextCleanerExporter()
            extracted_file = pdf_output_dir / f"{pdf_name}_extracted.txt"
            
            if extracted_file.exists():
                cleaned_text = cleaner.create_clean_text_file(
                    extracted_file,
                    pdf_output_dir / f"{pdf_name}_cleaned.txt"
                )
                
                cleaner.create_pdf_from_text(
                    cleaned_text,
                    pdf_output_dir / f"{pdf_name}_cleaned.pdf"
                )
                
                cleaner.create_word_from_text(
                    cleaned_text,
                    pdf_output_dir / f"{pdf_name}_cleaned.docx"
                )
            
            return {
                'file': pdf_name,
                'status': 'success',
                'pages': len(result['pages']),
                'chars': len(result['ocr_text'])
            }
            
        except Exception as e:
            print(f"❌ Erreur avec {pdf_path}: {e}")
            return {
                'file': Path(pdf_path).name,
                'status': 'error',
                'error': str(e)
            }
    
    def process_all(self, pattern="*.pdf"):
        """Traite tous les PDF correspondant au pattern"""
        pdf_files = list(self.input_dir.glob(pattern))
        
        if not pdf_files:
            print(f"❌ Aucun PDF trouvé dans {self.input_dir} avec pattern {pattern}")
            return
        
        print(f"🚀 Traitement de {len(pdf_files)} PDF...")
        
        # Traitement parallèle
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            future_to_pdf = {
                executor.submit(self.process_single_pdf, pdf): pdf 
                for pdf in pdf_files
            }
            
            for future in as_completed(future_to_pdf):
                result = future.result()
                self.results.append(result)
                
                if result['status'] == 'success':
                    print(f"✅ {result['file']} - {result['pages']} pages, {result['chars']} caractères")
                else:
                    print(f"❌ {result['file']} - Erreur: {result['error']}")
        
        # Génère le rapport
        self.generate_report()
    
    def generate_report(self):
        """Génère un rapport de traitement"""
        success_count = sum(1 for r in self.results if r['status'] == 'success')
        error_count = len(self.results) - success_count
        
        report = {
            'summary': {
                'total': len(self.results),
                'success': success_count,
                'errors': error_count
            },
            'results': self.results
        }
        
        # Sauvegarde le rapport
        report_file = self.output_dir / 'batch_report.json'
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        
        # Affiche le résumé
        print(f"\n📊 Rapport de traitement:")
        print(f"✅ Succès: {success_count}")
        print(f"❌ Erreurs: {error_count}")
        print(f"📁 Rapport détaillé: {report_file}")

def main():
    """Fonction principale"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Traitement par lot de PDF')
    parser.add_argument('--input', default='data/input', help='Répertoire d\'entrée')
    parser.add_argument('--output', default='data/output/batch', help='Répertoire de sortie')
    parser.add_argument('--pattern', default='*.pdf', help='Pattern des fichiers')
    parser.add_argument('--workers', type=int, default=2, help='Nombre de workers parallèles')
    
    args = parser.parse_args()
    
    print("🚀 PDF Toolkit - Traitement par lot")
    print("=" * 50)
    
    processor = BatchProcessor(args.input, args.output, args.workers)
    processor.process_all(args.pattern)
    
    print("\n🎉 Traitement par lot terminé!")

if __name__ == "__main__":
    main()

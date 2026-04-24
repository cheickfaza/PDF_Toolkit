#!/usr/bin/env python3
"""
PDF Text Extractor Tool
Extrait le texte de PDF complexes avec images et tableaux en utilisant plusieurs méthodes.
"""

import os
import sys
import argparse
import subprocess
import tempfile
import shutil
from pathlib import Path
import json
from typing import List, Dict, Optional

class PDFTextExtractor:
    def __init__(self, output_dir: str = "extracted_content"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
    def check_dependencies(self) -> Dict[str, bool]:
        """Vérifie les dépendances requises."""
        deps = {
            'pdfimages': shutil.which('pdfimages') is not None,
            'tesseract': shutil.which('tesseract') is not None,
            'pdftotext': shutil.which('pdftotext') is not None,
            'python': True
        }
        
        # Vérifie les modules Python
        try:
            import PIL
            deps['pillow'] = True
        except ImportError:
            deps['pillow'] = False
            
        try:
            import PyPDF2
            deps['pypdf2'] = True
        except ImportError:
            deps['pypdf2'] = False
            
        return deps
    
    def install_dependencies(self):
        """Installe les dépendances manquantes."""
        print("Installation des dépendances...")
        
        # Installation des paquets système
        subprocess.run(['sudo', 'apt-get', 'update'], check=False)
        subprocess.run(['sudo', 'apt-get', 'install', '-y', 'poppler-utils', 'tesseract-ocr', 'tesseract-ocr-fra'], check=False)
        
        # Installation des modules Python
        subprocess.run([sys.executable, '-m', 'pip', 'install', 'PyPDF2', 'Pillow'], check=False)
        
    def extract_text_direct(self, pdf_path: str) -> str:
        """Extrait le texte directement avec pdftotext."""
        try:
            result = subprocess.run(['pdftotext', '-layout', pdf_path, '-'], 
                                  capture_output=True, text=True)
            return result.stdout
        except Exception as e:
            print(f"Erreur extraction directe: {e}")
            return ""
    
    def extract_with_pypdf2(self, pdf_path: str) -> str:
        """Extrait le texte avec PyPDF2."""
        try:
            import PyPDF2
            with open(pdf_path, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                text = ""
                for i, page in enumerate(reader.pages):
                    page_text = page.extract_text()
                    text += f"\n--- Page {i+1} ---\n{page_text}\n"
                return text
        except ImportError:
            print("PyPDF2 non installé")
            return ""
        except Exception as e:
            print(f"Erreur PyPDF2: {e}")
            return ""
    
    def extract_images_from_pdf(self, pdf_path: str) -> List[str]:
        """Extrait les images du PDF avec pdfimages."""
        temp_dir = tempfile.mkdtemp()
        image_files = []
        
        try:
            # Extrait toutes les images
            result = subprocess.run(['pdfimages', '-all', pdf_path, f'{temp_dir}/image'], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                # Liste les fichiers images créés
                for file in os.listdir(temp_dir):
                    if file.startswith('image-'):
                        image_files.append(os.path.join(temp_dir, file))
                        
            return sorted(image_files)
        except Exception as e:
            print(f"Erreur extraction images: {e}")
            return []
        finally:
            # Nettoie le répertoire temporaire à la fin
            pass
    
    def ocr_image(self, image_path: str, languages: str = 'fra+eng') -> str:
        """Effectue l'OCR sur une image avec Tesseract."""
        try:
            temp_txt = image_path.replace('.jpg', '_ocr.txt').replace('.png', '_ocr.txt')
            result = subprocess.run(['tesseract', image_path, temp_txt.replace('.txt', ''), '-l', languages], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0 and os.path.exists(temp_txt):
                with open(temp_txt, 'r', encoding='utf-8') as f:
                    return f.read()
            return ""
        except Exception as e:
            print(f"Erreur OCR sur {image_path}: {e}")
            return ""
    
    def process_pdf(self, pdf_path: str, languages: str = 'fra+eng', 
                   include_ocr: bool = True, save_images: bool = False) -> Dict:
        """Traite un PDF complet et extrait tout le contenu."""
        pdf_path = Path(pdf_path)
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF non trouvé: {pdf_path}")
        
        print(f"Traitement de: {pdf_path.name}")
        
        result = {
            'pdf_name': pdf_path.name,
            'direct_text': '',
            'pypdf2_text': '',
            'ocr_text': '',
            'pages': [],
            'images': [],
            'errors': []
        }
        
        # 1. Extraction directe du texte
        print("Extraction directe du texte...")
        result['direct_text'] = self.extract_text_direct(str(pdf_path))
        
        # 2. Extraction avec PyPDF2
        print("Extraction avec PyPDF2...")
        result['pypdf2_text'] = self.extract_with_pypdf2(str(pdf_path))
        
        # 3. Extraction des images et OCR
        if include_ocr:
            print("Extraction des images...")
            image_files = self.extract_images_from_pdf(str(pdf_path))
            
            if save_images:
                images_dir = self.output_dir / 'images'
                images_dir.mkdir(exist_ok=True)
            
            for i, image_file in enumerate(image_files):
                print(f"OCR image {i+1}/{len(image_files)}...")
                
                # Sauvegarde l'image si demandé
                if save_images:
                    dest_image = images_dir / f"page_{i+1}{Path(image_file).suffix}"
                    shutil.copy2(image_file, dest_image)
                    result['images'].append(str(dest_image))
                
                # OCR
                ocr_text = self.ocr_image(image_file, languages)
                if ocr_text.strip():
                    result['pages'].append({
                        'page_number': i + 1,
                        'text': ocr_text,
                        'image_file': image_file
                    })
                    result['ocr_text'] += f"\n--- Page {i+1} ---\n{ocr_text}\n"
                
                # Nettoie le fichier temporaire OCR
                temp_txt = image_file.replace('.jpg', '_ocr.txt').replace('.png', '_ocr.txt')
                if os.path.exists(temp_txt):
                    os.remove(temp_txt)
        
        # Nettoie le répertoire temporaire
        if image_files:
            shutil.rmtree(os.path.dirname(image_files[0]), ignore_errors=True)
        
        return result
    
    def save_results(self, result: Dict, output_format: str = 'both'):
        """Sauvegarde les résultats dans différents formats."""
        base_name = Path(result['pdf_name']).stem
        
        # Format texte combiné
        if output_format in ['txt', 'both']:
            txt_file = self.output_dir / f"{base_name}_extracted.txt"
            with open(txt_file, 'w', encoding='utf-8') as f:
                f.write(f"=== Extraction de texte de {result['pdf_name']} ===\n\n")
                
                if result['direct_text'].strip():
                    f.write("=== TEXTE DIRECT ===\n")
                    f.write(result['direct_text'])
                    f.write("\n\n")
                
                if result['pypdf2_text'].strip():
                    f.write("=== TEXTE PYPDF2 ===\n")
                    f.write(result['pypdf2_text'])
                    f.write("\n\n")
                
                if result['ocr_text'].strip():
                    f.write("=== TEXTE OCR ===\n")
                    f.write(result['ocr_text'])
                    f.write("\n\n")
            
            print(f"Résultat sauvegardé: {txt_file}")
        
        # Format JSON
        if output_format in ['json', 'both']:
            json_file = self.output_dir / f"{base_name}_extracted.json"
            with open(json_file, 'w', encoding='utf-8') as f:
                json.dump(result, f, ensure_ascii=False, indent=2)
            
            print(f"Résultat JSON sauvegardé: {json_file}")
    
    def extract_summary(self, result: Dict) -> str:
        """Génère un résumé des résultats."""
        summary = f"""
Résumé de l'extraction pour {result['pdf_name']}:
- Texte direct: {len(result['direct_text'])} caractères
- Texte PyPDF2: {len(result['pypdf2_text'])} caractères  
- Texte OCR: {len(result['ocr_text'])} caractères
- Pages traitées: {len(result['pages'])}
- Images extraites: {len(result['images'])}
"""
        return summary

def main():
    parser = argparse.ArgumentParser(description='Extract text from complex PDFs with images and tables')
    parser.add_argument('pdf_file', help='Chemin vers le fichier PDF')
    parser.add_argument('-o', '--output', default='extracted_content', help='Répertoire de sortie')
    parser.add_argument('-l', '--languages', default='fra+eng', help='Langues OCR (ex: fra+eng)')
    parser.add_argument('--no-ocr', action='store_true', help='Désactiver l OCR')
    parser.add_argument('--save-images', action='store_true', help='Sauvegarder les images extraites')
    parser.add_argument('--format', choices=['txt', 'json', 'both'], default='both', help='Format de sortie')
    parser.add_argument('--install-deps', action='store_true', help='Installer les dépendances')
    
    args = parser.parse_args()
    
    extractor = PDFTextExtractor(args.output)
    
    # Installation des dépendances si demandé
    if args.install_deps:
        extractor.install_dependencies()
        return
    
    # Vérification des dépendances
    deps = extractor.check_dependencies()
    missing = [k for k, v in deps.items() if not v]
    
    if missing:
        print(f"Dépendances manquantes: {', '.join(missing)}")
        print("Utilisez --install-deps pour les installer")
        return
    
    try:
        # Traitement du PDF
        result = extractor.process_pdf(
            args.pdf_file, 
            languages=args.languages,
            include_ocr=not args.no_ocr,
            save_images=args.save_images
        )
        
        # Sauvegarde des résultats
        extractor.save_results(result, args.format)
        
        # Affichage du résumé
        print(extractor.extract_summary(result))
        
    except Exception as e:
        print(f"Erreur: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

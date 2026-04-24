#!/usr/bin/env python3
"""
Text Cleaner and Exporter
Nettoie le texte extrait des PDF (ignore tampons) et génère PDF/Word avec texte seul.
"""

import re
import os
from pathlib import Path
from typing import List, Dict
import sys

class TextCleanerExporter:
    def __init__(self):
        self.stamp_patterns = [
            # Patterns pour tampons courants
            r'CONFIDENTIEL',
            r'URGENT', 
            r'IMPORTANT',
            r'APPROUVÉ',
            r'REJETÉ',
            r'EN ATTENTE',
            r'VALIDÉ',
            r'SIGNÉ',
            r'[^a-zA-Z0-9\s]{3,}',  # Symboles non alphanumériques répétés
            r'^[|\/\\\-_]{3,}$',  # Lignes de symboles seuls
            r'^\s*[|\/\\\-_]{1,}\s*$',  # Lignes avec seulement quelques symboles
            r'^[A-Z]{2,}\s*$',  # Seulement des majuscules (tampons)
            r'\b\d{2}\/\d{2}\/\d{4}\b',  # Dates (potentiels tampons)
            r'\b\d{2}:\d{2}\b',  # Heures
            r'^[A-Z]+\s*\d{4}$',  # Année après majuscules
        ]
        
        self.table_noise = [
            r'^\s*[|+\-]{5,}\s*$',  # Lignes de tableaux
            r'^\s*={5,}\s*$',  # Lignes de séparation
            r'^\s*-{5,}\s*$',  # Lignes de séparation
            r'^\s*_+\s*$',  # Lignes de soulignement
        ]
    
    def clean_text(self, text: str) -> str:
        """Nettoie le texte en ignorant les tampons et le bruit des tableaux."""
        lines = text.split('\n')
        cleaned_lines = []
        
        for line in lines:
            line = line.strip()
            
            # Ignore les lignes vides
            if not line:
                continue
                
            # Vérifie si c'est un tampon
            is_stamp = False
            for pattern in self.stamp_patterns:
                if re.search(pattern, line, re.IGNORECASE):
                    is_stamp = True
                    break
            
            # Vérifie si c'est du bruit de tableau
            is_table_noise = False
            for pattern in self.table_noise:
                if re.search(pattern, line):
                    is_table_noise = True
                    break
            
            # Ignore les lignes trop courtes avec des symboles
            if len(line) < 3 and re.search(r'[^a-zA-Z0-9\s]', line):
                is_stamp = True
            
            if not is_stamp and not is_table_noise:
                # Nettoie la ligne
                line = self.clean_line(line)
                if line:  # Ajoute seulement si non vide après nettoyage
                    cleaned_lines.append(line)
        
        return '\n'.join(cleaned_lines)
    
    def clean_line(self, line: str) -> str:
        """Nettoie une ligne individuelle."""
        # Remplace les caractères problématiques
        line = re.sub(r'[^\w\sàâäéèêëïîôöùûüÿçÀÂÄÉÈÊËÏÎÔÖÙÛÜŸÇ\.,;:!?\'"\-\(\)]', ' ', line)
        
        # Nettoie les espaces multiples
        line = re.sub(r'\s+', ' ', line)
        
        # Corrige les erreurs OCR courantes
        corrections = {
            'lun': 'lun',
            'lunv': 'lun',
            'del': 'del',
            'deI': 'de',
            'In': 'un',
            'Ia': 'la',
            'leI': 'le',
            'des': 'des',
            'dun': 'dun',
            'pour In': 'pour un',
            'de In': 'de un',
            'et In': 'et un',
            'a In': 'a un',
        }
        
        for wrong, correct in corrections.items():
            line = line.replace(wrong, correct)
        
        return line.strip()
    
    def extract_from_file(self, file_path: str) -> str:
        """Extrait et nettoie le texte d'un fichier."""
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extrait seulement la partie OCR du fichier
        ocr_start = content.find('=== TEXTE OCR ===')
        if ocr_start != -1:
            ocr_text = content[ocr_start:]
        else:
            ocr_text = content
        
        return self.clean_text(ocr_text)
    
    def create_clean_text_file(self, input_path: str, output_path: str):
        """Crée un fichier texte nettoyé."""
        cleaned_text = self.extract_from_file(input_path)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(cleaned_text)
        
        print(f"Texte nettoyé sauvegardé: {output_path}")
        return cleaned_text
    
    def create_pdf_from_text(self, text: str, output_path: str):
        """Crée un fichier PDF à partir du texte."""
        try:
            from reportlab.lib.pagesizes import letter, A4
            from reportlab.pdfgen import canvas
            from reportlab.lib.units import inch
            from reportlab.pdfbase.ttfonts import TTFont
            from reportlab.pdfbase import pdfmetrics
            
            # Enregistre une police qui supporte le français
            try:
                pdfmetrics.registerFont(TTFont('DejaVu', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
                font_name = 'DejaVu'
            except:
                font_name = 'Helvetica'
            
            c = canvas.Canvas(str(output_path), pagesize=A4)
            width, height = A4
            
            # Configuration
            margin = 50
            font_size = 11
            line_height = 14
            
            c.setFont(font_name, font_size)
            
            # Découpe le texte en lignes
            lines = text.split('\n')
            y_position = height - margin
            
            for line in lines:
                if y_position < margin:
                    c.showPage()
                    y_position = height - margin
                    c.setFont(font_name, font_size)
                
                # Gère les lignes trop longues
                if len(line) > 80:
                    words = line.split(' ')
                    current_line = ''
                    
                    for word in words:
                        test_line = current_line + ' ' + word if current_line else word
                        if len(test_line) < 80:
                            current_line = test_line
                        else:
                            if current_line:
                                c.drawString(margin, y_position, current_line)
                                y_position -= line_height
                            current_line = word
                    
                    if current_line:
                        c.drawString(margin, y_position, current_line)
                        y_position -= line_height
                else:
                    c.drawString(margin, y_position, line)
                    y_position -= line_height
            
            c.save()
            print(f"PDF créé: {output_path}")
            
        except ImportError:
            print("Installation de reportlab requise...")
            os.system(f"{sys.executable} -m pip install --break-system-packages reportlab")
            self.create_pdf_from_text(text, output_path)
    
    def create_word_from_text(self, text: str, output_path: str):
        """Crée un fichier Word à partir du texte."""
        try:
            from docx import Document
            from docx.shared import Pt
            from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
            
            doc = Document()
            
            # Configure le style
            style = doc.styles['Normal']
            font = style.font
            font.name = 'Times New Roman'
            font.size = Pt(11)
            
            # Ajoute le texte
            paragraphs = text.split('\n\n')
            
            for para_text in paragraphs:
                if para_text.strip():
                    para = doc.add_paragraph()
                    para.text = para_text.strip()
                    para.style = doc.styles['Normal']
            
            doc.save(output_path)
            print(f"Document Word créé: {output_path}")
            
        except ImportError:
            print("Installation de python-docx requise...")
            os.system(f"{sys.executable} -m pip install --break-system-packages python-docx")
            self.create_word_from_text(text, output_path)

def main():
    cleaner = TextCleanerExporter()
    
    input_file = "/home/white/Bureau/CyberWar/extracted_content/Document 14_extracted.txt"
    output_dir = Path("/home/white/Bureau/CyberWar/cleaned_output")
    output_dir.mkdir(exist_ok=True)
    
    print("Nettoyage du texte...")
    cleaned_text = cleaner.create_clean_text_file(
        input_file, 
        output_dir / "Document_14_cleaned.txt"
    )
    
    print("Génération du PDF...")
    cleaner.create_pdf_from_text(
        cleaned_text,
        output_dir / "Document_14_cleaned.pdf"
    )
    
    print("Génération du document Word...")
    cleaner.create_word_from_text(
        cleaned_text,
        output_dir / "Document_14_cleaned.docx"
    )
    
    print(f"\nFichiers générés dans: {output_dir}")
    print("- Document_14_cleaned.txt")
    print("- Document_14_cleaned.pdf") 
    print("- Document_14_cleaned.docx")

if __name__ == "__main__":
    main()

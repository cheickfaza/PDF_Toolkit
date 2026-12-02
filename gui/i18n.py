"""Bilingual strings (French / English) for the PDF Toolkit desktop app."""

STRINGS = {
    "fr": {
        "app_name": "PDF Toolkit",
        "tagline": "Gratuit · Open source · 100% hors ligne",
        "footer_offline": "Vos fichiers ne quittent jamais votre ordinateur.",
        "footer_repo": "Projet GitHub",
        "nav_extract": "Extraire le texte",
        "nav_merge": "Fusionner des PDF",
        "nav_split": "Diviser un PDF",
        "nav_clean": "Nettoyer & convertir",
        "nav_meta": "Supprimer métadonnées",
        "nav_about": "À propos",
        "choose_pdf_files": "Choisir des fichiers PDF",
        "choose_txt_file": "Choisir un fichier .txt extrait",
        "add_pdfs": "Ajouter des PDF",
        "no_files": "Aucun fichier sélectionné",
        "files_selected": "{n} fichier(s) sélectionné(s)",
        "output_label": "Dossier de sortie",
        "browse": "Parcourir…",
        "run": "Lancer",
        "running": "Traitement en cours…",
        "clear": "Réinitialiser",
        "open_folder": "Ouvrir le dossier",
        "log_ready": "Prêt. Sélectionnez des fichiers puis lancez un outil.",
        "done": "Terminé ! {n} fichier(s) créé(s) dans :",
        "error": "Erreur",
        "err_no_pdf": "Sélectionnez au moins un fichier PDF.",
        "err_no_txt": "Sélectionnez un fichier .txt à nettoyer.",
        "err_merge": "La fusion nécessite au moins 2 fichiers PDF.",
        "err_range": "Plage invalide. Exemple valide : 1-3, 5",
        "err_bad_n": "Entrez un nombre de pages valide (ex. 2).",
        "extract_title": "Extraire le texte",
        "extract_desc": (
            "Récupère le texte d'un ou plusieurs PDF dans des fichiers TXT "
            "et JSON. Les PDF scannés sont pris en charge via OCR lorsque "
            "Tesseract est installé."
        ),
        "extract_ocr": "OCR pour les PDF scannés (nécessite Tesseract)",
        "extract_ocr_off": "Tesseract introuvable : OCR désactivé. Les PDF texte fonctionnent normalement.",
        "extract_lang": "Langues OCR",
        "extract_format": "Format de sortie",
        "extract_poppler_ok": "Poppler détecté : mise en page conservée.",
        "extract_poppler_off": "Extracteur intégré (PyPDF2). Installez Poppler pour une meilleure mise en page.",
        "extract_ok": "Extraction réussie : {pages} page(s), {chars} caractères.",
        "merge_title": "Fusionner des PDF",
        "merge_desc": (
            "Assemble plusieurs PDF en un seul document. Utilisez les flèches "
            "pour réordonner les fichiers avant la fusion."
        ),
        "merge_hint": "Astuce : l'ordre de la liste = l'ordre du document final.",
        "merge_ok": "Fusion réussie : {n} PDF assemblés ({pages} pages).",
        "split_title": "Diviser un PDF",
        "split_desc": (
            "Découpe un PDF en plusieurs fichiers : une page par fichier, une "
            "plage de pages précise, ou des blocs de N pages."
        ),
        "split_mode": "Mode",
        "split_all": "Un PDF par page",
        "split_range": "Plage personnalisée",
        "split_chunk": "Toutes les N pages",
        "split_value": "Valeur",
        "split_range_ph": "ex. 1-3, 5",
        "split_chunk_ph": "ex. 2",
        "split_ok": "Division réussie : {n} fichier(s) créé(s).",
        "clean_title": "Nettoyer & convertir",
        "clean_desc": (
            "Nettoie un texte extrait (tampons, bruit de tableaux, erreurs "
            "OCR courantes) puis l'exporte en TXT, PDF ou Word."
        ),
        "clean_formats": "Formats d'export",
        "clean_ok": "Nettoyage réussi : {chars} caractères conservés.",
        "meta_title": "Supprimer les métadonnées",
        "meta_desc": (
            "Réécrit un ou plusieurs PDF sans aucune métadonnée (auteur, "
            "logiciel, dates…). Idéal avant de partager un document."
        ),
        "meta_ok": "Métadonnées supprimées : {n} fichier(s) nettoyé(s).",
        "meta_fields": "Champs supprimés : {fields}",
        "meta_none": "Aucune métadonnée trouvée dans {file}.",
        "about_title": "À propos",
        "about_desc": "Informations sur l'application, son auteur et son code source.",
        "about_version": "Version",
        "about_author": "Auteur",
        "about_license": "Licence",
        "about_github": "Code source sur GitHub",
        "about_releases": "Télécharger la dernière version",
        "about_body": (
            "PDF Toolkit est une boîte à outils PDF gratuite et open source. "
            "Tout le traitement est effectué localement : aucune connexion "
            "Internet n'est requise, aucun fichier n'est envoyé en ligne."
        ),
        "download_desktop": "Application desktop",
        "confirm_clear": "Sélection réinitialisée.",
        "progress_step": "Fichier {i}/{n}…",
    },
    "en": {
        "app_name": "PDF Toolkit",
        "tagline": "Free · Open source · 100% offline",
        "footer_offline": "Your files never leave your computer.",
        "footer_repo": "GitHub project",
        "nav_extract": "Extract text",
        "nav_merge": "Merge PDFs",
        "nav_split": "Split PDF",
        "nav_clean": "Clean & convert",
        "nav_meta": "Remove metadata",
        "nav_about": "About",
        "choose_pdf_files": "Choose PDF file(s)",
        "choose_txt_file": "Choose an extracted .txt file",
        "add_pdfs": "Add PDFs",
        "no_files": "No file selected yet",
        "files_selected": "{n} file(s) selected",
        "output_label": "Output folder",
        "browse": "Browse…",
        "run": "Run",
        "running": "Processing…",
        "clear": "Reset",
        "open_folder": "Open folder",
        "log_ready": "Ready. Select files, then run a tool.",
        "done": "Done! {n} file(s) written to:",
        "error": "Error",
        "err_no_pdf": "Select at least one PDF file.",
        "err_no_txt": "Select a .txt file to clean.",
        "err_merge": "Merging requires at least 2 PDF files.",
        "err_range": "Invalid range. Valid example: 1-3, 5",
        "err_bad_n": "Enter a valid number of pages (e.g. 2).",
        "extract_title": "Extract text",
        "extract_desc": (
            "Pulls the text out of one or more PDFs into TXT and JSON "
            "files. Scanned PDFs are supported through OCR when Tesseract "
            "is installed."
        ),
        "extract_ocr": "OCR for scanned PDFs (requires Tesseract)",
        "extract_ocr_off": "Tesseract not found: OCR disabled. Text PDFs still work.",
        "extract_lang": "OCR languages",
        "extract_format": "Output format",
        "extract_poppler_ok": "Poppler detected: layout is kept.",
        "extract_poppler_off": "Built-in extractor (PyPDF2). Install Poppler for better layout.",
        "extract_ok": "Extraction finished: {pages} page(s), {chars} characters.",
        "merge_title": "Merge PDFs",
        "merge_desc": (
            "Combines several PDFs into a single document. Use the arrows "
            "to reorder files before merging."
        ),
        "merge_hint": "Tip: list order = final document order.",
        "merge_ok": "Merge finished: {n} PDFs combined ({pages} pages).",
        "split_title": "Split PDF",
        "split_desc": (
            "Breaks a PDF into several files: one file per page, a custom "
            "page range, or chunks of N pages."
        ),
        "split_mode": "Mode",
        "split_all": "One PDF per page",
        "split_range": "Custom range",
        "split_chunk": "Every N pages",
        "split_value": "Value",
        "split_range_ph": "e.g. 1-3, 5",
        "split_chunk_ph": "e.g. 2",
        "split_ok": "Split finished: {n} file(s) created.",
        "clean_title": "Clean & convert",
        "clean_desc": (
            "Cleans extracted text (stamps, table noise, common OCR "
            "mistakes) then exports it to TXT, PDF or Word."
        ),
        "clean_formats": "Export formats",
        "clean_ok": "Cleaning finished: {chars} characters kept.",
        "meta_title": "Remove metadata",
        "meta_desc": (
            "Rewrites one or more PDFs without any metadata (author, "
            "software, dates…). Perfect before sharing a document."
        ),
        "meta_ok": "Metadata removed: {n} file(s) cleaned.",
        "meta_fields": "Removed fields: {fields}",
        "meta_none": "No metadata found in {file}.",
        "about_title": "About",
        "about_desc": "Information about the application, its author and its source code.",
        "about_version": "Version",
        "about_author": "Author",
        "about_license": "License",
        "about_github": "Source code on GitHub",
        "about_releases": "Download the latest release",
        "about_body": (
            "PDF Toolkit is a free and open-source PDF toolbox. Everything "
            "runs locally: no Internet connection required, no file is "
            "ever uploaded."
        ),
        "download_desktop": "Desktop application",
        "confirm_clear": "Selection cleared.",
        "progress_step": "File {i}/{n}…",
    },
}


def t(lang: str, key: str, **kwargs) -> str:
    """Translate a key in the given language, with optional formatting."""
    text = STRINGS.get(lang, STRINGS["en"]).get(key) or STRINGS["en"].get(key, key)
    if kwargs:
        try:
            text = text.format(**kwargs)
        except (KeyError, IndexError):
            pass
    return text

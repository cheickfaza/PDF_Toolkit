#!/usr/bin/env python3
"""
Script pour créer automatiquement le dépôt GitHub
Nécessite GitHub CLI (gh) d'installé
"""

import subprocess
import sys
import json

def run_command(cmd, check=True):
    """Exécute une commande et retourne le résultat"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, check=check)
        return result.stdout.strip(), result.stderr.strip()
    except subprocess.CalledProcessError as e:
        return e.stdout.strip(), e.stderr.strip()

def create_github_repo():
    """Crée le dépôt GitHub automatiquement"""
    
    print("🚀 Création automatique du dépôt GitHub...")
    print("=" * 50)
    
    # Vérifie si GitHub CLI est installé
    stdout, stderr = run_command("gh --version")
    if stderr:
        print("❌ GitHub CLI (gh) n'est pas installé")
        print("Installation :")
        print("  sudo apt install gh  # Ubuntu/Debian")
        print("  brew install gh      # macOS")
        print("  winget install gh    # Windows")
        print("\nOu suivez les instructions manuelles dans GITHUB_SETUP.md")
        return False
    
    print(f"✅ GitHub CLI trouvé: {stdout}")
    
    # Vérifie si l'utilisateur est connecté
    stdout, stderr = run_command("gh auth status")
    if "not logged" in stderr.lower():
        print("❌ Vous n'êtes pas connecté à GitHub")
        print("Connectez-vous avec : gh auth login")
        return False
    
    print("✅ Authentification GitHub vérifiée")
    
    # Crée le dépôt
    print("\n📁 Création du dépôt cheickfaza/PDF_Toolkit...")
    
    cmd = """gh repo create cheickfaza/PDF_Toolkit \
        --public \
        --description "Suite complète de traitement PDF avec OCR avancé, nettoyage intelligent et export multi-formats" \
        --clone=false \
        --source=. \
        --push=false"""
    
    stdout, stderr = run_command(cmd)
    
    if "already exists" in stderr.lower():
        print("⚠️  Le dépôt existe déjà")
        print("✅ Tentative de push...")
        # Tente de pousser quand même
        push_result = run_command("git push -u origin main")
        if "error" not in push_result[1].lower():
            print("🎉 Push réussi !")
            return True
        else:
            print("❌ Erreur de push")
            return False
    
    elif stderr:
        print(f"❌ Erreur lors de la création: {stderr}")
        return False
    
    else:
        print("✅ Dépôt créé avec succès!")
    
    # Pousse le code
    print("\n📤 Push du code vers GitHub...")
    stdout, stderr = run_command("git push -u origin main")
    
    if stderr and "error" in stderr.lower():
        print(f"❌ Erreur de push: {stderr}")
        return False
    
    print("🎉 Code poussé avec succès!")
    
    # Ajoute les topics
    print("\n🏷️  Ajout des topics...")
    topics_cmd = """gh repo edit cheickfaza/PDF_Toolkit \
        --add-topic python \
        --add-topic pdf-processing \
        --add-topic ocr \
        --add-topic text-extraction \
        --add-topic document-analysis \
        --add-topic open-source \
        --add-topic cli-tool"""
    
    stdout, stderr = run_command(topics_cmd, check=False)
    if not stderr:
        print("✅ Topics ajoutés")
    
    # Affiche le lien
    print("\n🎉 Dépôt créé et configuré!")
    print("🔗 Lien: https://github.com/cheickfaza/PDF_Toolkit")
    print("\n📋 Prochaines étapes:")
    print("1. Visitez votre dépôt")
    print("2. Configurez GitHub Pages si souhaité")
    print("3. Créez une Release v1.0.0")
    print("4. Partagez le projet!")
    
    return True

def main():
    """Fonction principale"""
    print("PDF Toolkit - Configuration GitHub Automatique")
    print("=" * 50)
    
    success = create_github_repo()
    
    if success:
        print("\n🎉 Configuration terminée avec succès!")
        print("Votre projet est maintenant disponible sur GitHub!")
    else:
        print("\n❌ Erreur lors de la configuration")
        print("Veuillez suivre les instructions manuelles dans GITHUB_SETUP.md")
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())

# Contributing to PDF Toolkit

🎉 Merci de vous intéresser à contribuer à PDF Toolkit !

---

## 📋 Table des matières

- [Comment contribuer](#comment-contribuer)
- [Processus de développement](#processus-de-développement)
- [Rapports de bugs](#rapports-de-bugs)
- [Demandes de fonctionnalités](#demandes-de-fonctionnalités)
- [Style de code](#style-de-code)
- [Tests](#tests)
- [Documentation](#documentation)

---

## 🤝 Comment contribuer

### 1. Fork le projet

```bash
# Fork sur GitHub puis clonez votre fork
git clone https://github.com/VOTRE_USERNAME/PDF_Toolkit.git
cd PDF_Toolkit
```

### 2. Créez une branche

```bash
# Créez une branche pour votre contribution
git checkout -b feature/nouvelle-fonctionnalite
# ou
git checkout -b fix/correction-bug
```

### 3. Installez l'environnement de développement

```bash
# Installation des dépendances
./scripts/setup.sh

# Installation des dépendances de développement
pip install --break-system-packages pytest pytest-cov black flake8
```

### 4. Faites vos modifications

- Suivez le [style de code](#style-de-code)
- Ajoutez des [tests](#tests)
- Mettez à jour la [documentation](#documentation)

### 5. Testez vos modifications

```bash
# Lancez tous les tests
python3 -m pytest tests/

# Vérifiez le style de code
black --check src/ examples/
flake8 src/ examples/

# Testez l'installation
python3 examples/test_installation.py
```

### 6. Soumettez votre contribution

```bash
# Commit vos modifications
git add .
git commit -m "feat: ajoute nouvelle fonctionnalité"

# Push vers votre fork
git push origin feature/nouvelle-fonctionnalite

# Créez une Pull Request sur GitHub
```

---

## 🔄 Processus de développement

### Types de contributions

1. **🐛 Corrections de bugs**
2. **✨ Nouvelles fonctionnalités**
3. **📚 Documentation**
4. **🧪 Tests**
5. **🎨 Améliorations de code**

### Workflow

1. **Issue** : Créez une issue pour discuter de la modification
2. **Branche** : Créez une branche depuis `main`
3. **Développement** : Implémentez la fonctionnalité
4. **Tests** : Ajoutez des tests couvrant votre code
5. **Documentation** : Mettez à jour la documentation
6. **PR** : Soumettez une Pull Request
7. **Review** : Attendez la review et les modifications
8. **Merge** : Une fois approuvée, la PR sera mergée

---

## 🐛 Rapports de bugs

### Avant de rapporter un bug

1. **Recherchez** si le bug n'existe pas déjà
2. **Vérifiez** que vous utilisez la dernière version
3. **Essayez** de reproduire le bug avec un exemple minimal

### Comment rapporter un bug

Utilisez le [template d'issue de bug](.github/ISSUE_TEMPLATE/bug_report.md) et incluez :

- **Description claire** du problème
- **Étapes pour reproduire**
- **Comportement attendu** vs **comportement actuel**
- **Informations système** (OS, Python, versions)
- **Logs** ou messages d'erreur
- **Exemple minimal** si possible

### Exemple de rapport de bug

```markdown
## Description
Le script échoue lors du traitement de PDF avec des images spécifiques

## Étapes pour reproduire
1. `python3 src/pdf_text_extractor.py test.pdf`
2. Le script plante avec une erreur de mémoire

## Comportement attendu
Le PDF devrait être traité sans erreur

## Comportement actuel
```
MemoryError: Unable to allocate array
```

## Informations système
- OS: Ubuntu 22.04
- Python: 3.10
- PDF Toolkit: v1.0.0
```

---

## ✨ Demandes de fonctionnalités

### Avant de proposer une fonctionnalité

1. **Recherchez** si la fonctionnalité n'existe pas déjà
2. **Vérifiez** qu'elle correspond au projet
3. **Pensez** à l'impact sur les autres utilisateurs

### Comment proposer une fonctionnalité

Utilisez le [template de demande de fonctionnalité](.github/ISSUE_TEMPLATE/feature_request.md) :

- **Titre clair** de la fonctionnalité
- **Description** détaillée
- **Cas d'usage** et bénéfices
- **Solution proposée** (optionnelle)
- **Alternatives considérées**

---

## 🎨 Style de code

### Python

Nous utilisons [Black](https://black.readthedocs.io/) pour le formatage du code :

```bash
# Formatage automatique
black src/ examples/ tests/

# Vérification
black --check src/ examples/ tests/
```

### Règles de style

- **Indentation** : 4 espaces
- **Lignes** : Maximum 88 caractères
- **Noms de variables** : `snake_case`
- **Noms de classes** : `PascalCase`
- **Constantes** : `UPPER_SNAKE_CASE`
- **Docstrings** : Format Google style

### Exemple de code

```python
class PDFProcessor:
    """Classe pour traiter les fichiers PDF.
    
    Attributes:
        output_dir (str): Répertoire de sortie
        
    Example:
        >>> processor = PDFProcessor("output")
        >>> result = processor.process("document.pdf")
    """
    
    def __init__(self, output_dir: str) -> None:
        """Initialise le processeur PDF.
        
        Args:
            output_dir: Répertoire de sortie pour les résultats
        """
        self.output_dir = Path(output_dir)
    
    def process(self, pdf_path: str) -> Dict[str, Any]:
        """Traite un fichier PDF.
        
        Args:
            pdf_path: Chemin vers le fichier PDF
            
        Returns:
            Dictionnaire contenant les résultats du traitement
            
        Raises:
            FileNotFoundError: Si le fichier n'existe pas
        """
        # Implémentation...
```

---

## 🧪 Tests

### Types de tests

1. **Tests unitaires** : Pour les fonctions individuelles
2. **Tests d'intégration** : Pour les workflows complets
3. **Tests de régression** : Pour éviter les régressions

### Écrire des tests

```python
# tests/test_extractor.py
import pytest
from src.pdf_text_extractor import PDFTextExtractor

class TestPDFTextExtractor:
    def test_init(self):
        """Test l'initialisation de la classe."""
        extractor = PDFTextExtractor("test_output")
        assert extractor.output_dir.name == "test_output"
    
    def test_check_dependencies(self):
        """Test la vérification des dépendances."""
        extractor = PDFTextExtractor()
        deps = extractor.check_dependencies()
        assert isinstance(deps, dict)
        assert "python" in deps
    
    @pytest.mark.parametrize("pdf_file", ["test1.pdf", "test2.pdf"])
    def test_process_pdf(self, pdf_file):
        """Test le traitement de PDF."""
        extractor = PDFTextExtractor()
        # Test implementation...
```

### Lancer les tests

```bash
# Tous les tests
python3 -m pytest tests/

# Tests avec coverage
python3 -m pytest --cov=src tests/

# Tests spécifiques
python3 -m pytest tests/test_extractor.py

# Tests avec verbose
python3 -m pytest -v tests/
```

---

## 📚 Documentation

### Types de documentation

1. **Code documentation** : Docstrings et commentaires
2. **API documentation** : Référence complète des API
3. **User documentation** : Tutoriels et guides
4. **Developer documentation** : Guide de contribution

### Écrire de la documentation

- **Docstrings** : Format Google style
- **README** : Clair et concis
- **Tutoriels** : Pas-à-pas avec exemples
- **API** : Complète et à jour

### Exemple de docstring

```python
def extract_text(pdf_path: str, languages: str = "fra+eng") -> str:
    """Extrait le texte d'un fichier PDF.
    
    Cette fonction utilise plusieurs méthodes d'extraction pour obtenir
    le maximum de texte d'un PDF, y compris les images via OCR.
    
    Args:
        pdf_path: Chemin vers le fichier PDF à traiter
        languages: Langues pour l'OCR (format: 'fra+eng')
        
    Returns:
        Texte extrait du PDF
        
    Raises:
        FileNotFoundError: Si le fichier PDF n'existe pas
        ValueError: Si le format du fichier n'est pas supporté
        
    Example:
        >>> text = extract_text("document.pdf", "fra+eng")
        >>> print(text[:100])  # Premiers 100 caractères
    """
```

---

## 🔔 Guidelines de contribution

### ✅ À faire

- **Testez** vos modifications
- **Documentez** votre code
- **Suivez** le style de code
- **Soyez** patient avec les reviews
- **Communiquez** clairement

### ❌ À ne pas faire

- **Mélanger** plusieurs fonctionnalités dans une PR
- **Oublier** les tests
- **Committer** des fichiers sensibles
- **Forcer** le merge sans review
- **Ignorer** les feedbacks

---

## 🏆 Reconnaissance

Les contributeurs seront reconnus dans :

- **README.md** : Section contributeurs
- **CHANGELOG.md** : Pour chaque version
- **GitHub Contributors** : Statistiques automatiques

---

## 📞 Contact

Pour toute question sur la contribution :

- 📧 **Email** : contribute@pdf-toolkit.com
- 💬 **Discord** : [Serveur Discord](https://discord.gg/pdf-toolkit)
- 🐛 **Issues** : [GitHub Issues](https://github.com/user/pdf-toolkit/issues)

---

## 📜 Licence

En contribuant, vous acceptez que vos contributions soient sous la même licence [MIT](LICENSE).

---

*Merci de contribuer à PDF Toolkit ! 🎉*

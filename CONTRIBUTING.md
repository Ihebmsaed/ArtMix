# 🤝 Guide de Contribution - ArtMix

Merci de votre intérêt pour contribuer à ArtMix ! Ce document vous guidera à travers le processus de contribution.

## 📋 Table des matières

- [Code de conduite](#code-de-conduite)
- [Comment contribuer](#comment-contribuer)
- [Standards de code](#standards-de-code)
- [Process de Pull Request](#process-de-pull-request)
- [Reporting de bugs](#reporting-de-bugs)
- [Suggestions de fonctionnalités](#suggestions-de-fonctionnalités)

---

## 📜 Code de conduite

### Notre engagement

Nous nous engageons à faire de la participation à ce projet une expérience sans harcèlement pour tous, indépendamment de :
- L'âge
- La taille corporelle
- Le handicap
- L'ethnicité
- L'identité et l'expression de genre
- Le niveau d'expérience
- La nationalité
- L'apparence personnelle
- La race
- La religion
- L'identité et l'orientation sexuelle

### Standards

Exemples de comportements acceptables :
- ✅ Utiliser un langage accueillant et inclusif
- ✅ Respecter les points de vue différents
- ✅ Accepter gracieusement les critiques constructives
- ✅ Se concentrer sur ce qui est le mieux pour la communauté
- ✅ Faire preuve d'empathie envers les autres membres

Exemples de comportements inacceptables :
- ❌ Utilisation de langage ou d'images sexualisées
- ❌ Commentaires trolls, insultants ou dérogatoires
- ❌ Harcèlement public ou privé
- ❌ Publication d'informations privées sans permission
- ❌ Autres conduites inappropriées dans un cadre professionnel

---

## 🚀 Comment contribuer

### 1. Fork le projet
```bash
# Via GitHub : cliquer sur "Fork"
# Puis cloner votre fork
git clone https://github.com/VOTRE-USERNAME/artmix.git
cd artmix
```

### 2. Créer une branche
```bash
git checkout -b feature/ma-nouvelle-fonctionnalite
# ou
git checkout -b fix/correction-bug
```

Conventions de nommage des branches :
- `feature/` : Nouvelles fonctionnalités
- `fix/` : Corrections de bugs
- `docs/` : Documentation
- `refactor/` : Refactoring de code
- `test/` : Ajout de tests
- `style/` : Formatage, style

### 3. Développer

#### Setup environnement
```bash
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
python manage.py migrate
```

#### Effectuer vos modifications
- Écrire du code propre et commenté (en français)
- Suivre les standards de code (voir ci-dessous)
- Ajouter des tests si nécessaire
- Mettre à jour la documentation

### 4. Tester
```bash
# Lancer les tests
python manage.py test

# Vérifier le code
python manage.py check

# Vérifier les migrations
python manage.py makemigrations --check
```

### 5. Commit
```bash
git add .
git commit -m "feat: ajouter fonctionnalité X"
```

Conventions de messages de commit (Conventional Commits) :
- `feat:` Nouvelle fonctionnalité
- `fix:` Correction de bug
- `docs:` Documentation
- `style:` Formatage
- `refactor:` Refactoring
- `test:` Tests
- `chore:` Tâches de maintenance

Exemples :
```
feat: ajouter filtre par couleur dans la galerie
fix: corriger le bug de chargement d'image
docs: mettre à jour le README avec instructions MySQL
```

### 6. Push
```bash
git push origin feature/ma-nouvelle-fonctionnalite
```

### 7. Créer une Pull Request
1. Aller sur GitHub
2. Cliquer sur "New Pull Request"
3. Remplir le template (voir ci-dessous)
4. Attendre la revue

---

## 📝 Standards de code

### Python / Django

#### Style
- Suivre **PEP 8**
- Utiliser **4 espaces** pour l'indentation
- Longueur de ligne max : **100 caractères**
- Commentaires en **français**

#### Bonnes pratiques
```python
# ✅ BON
class User(AbstractBaseUser):
    """
    Modèle utilisateur personnalisé.
    Gère l'authentification et les préférences.
    """
    email = models.EmailField(unique=True, verbose_name="Email")
    
    def get_full_name(self):
        """Retourne le nom complet de l'utilisateur"""
        return self.nom

# ❌ MAUVAIS
class user(AbstractBaseUser):
    email=models.EmailField(unique=True)
    def getFullName(self):return self.nom
```

#### Imports
```python
# Standard library
import os
import sys

# Django
from django.db import models
from django.contrib.auth import authenticate

# Third-party
from PIL import Image

# Local
from .models import User
from .ai_engine import generate_art
```

### HTML / Templates

```html
<!-- ✅ BON : Indentation, commentaires clairs -->
{% extends 'base.html' %}

{% block content %}
<section class="hero">
    <div class="container">
        <h1>{{ title }}</h1>
    </div>
</section>
{% endblock %}

<!-- ❌ MAUVAIS : Pas d'indentation -->
{% extends 'base.html' %}
{% block content %}<section><div><h1>{{title}}</h1></div></section>{% endblock %}
```

### CSS

```css
/* ✅ BON : Organisation, commentaires */
/* ==================== NAVIGATION ==================== */
.navbar {
    background: var(--primary-color);
    padding: 1rem 0;
}

.nav-menu {
    display: flex;
    gap: 1rem;
}

/* ❌ MAUVAIS : Pas d'organisation */
.navbar{background:#333;padding:10px}
.nav-menu{display:flex;gap:10px}
```

### JavaScript

```javascript
// ✅ BON : Fonctions documentées, noms explicites
/**
 * Génère une œuvre d'art via l'API
 * @param {Object} params - Paramètres de génération
 * @returns {Promise} Résultat de la génération
 */
async function generateArtwork(params) {
    const response = await fetch('/api/generate/', {
        method: 'POST',
        body: JSON.stringify(params)
    });
    return response.json();
}

// ❌ MAUVAIS : Pas de commentaires, noms cryptiques
async function gen(p){const r=await fetch('/api/generate/',{method:'POST',body:JSON.stringify(p)});return r.json();}
```

---

## 🔄 Process de Pull Request

### Template PR

Lors de la création d'une PR, remplir ce template :

```markdown
## Description
[Description claire de ce qui a été changé et pourquoi]

## Type de changement
- [ ] 🐛 Bug fix (changement non-cassant qui corrige un problème)
- [ ] ✨ Nouvelle fonctionnalité (changement non-cassant qui ajoute une fonctionnalité)
- [ ] 💥 Breaking change (correction ou fonctionnalité causant un changement cassant)
- [ ] 📝 Documentation

## Tests
- [ ] Tests unitaires ajoutés
- [ ] Tests manuels effectués
- [ ] Tous les tests passent

## Checklist
- [ ] Code suit les standards du projet
- [ ] Auto-revue du code effectuée
- [ ] Commentaires ajoutés dans les zones complexes
- [ ] Documentation mise à jour
- [ ] Aucun avertissement généré
- [ ] Tests ajoutés prouvant que la correction fonctionne
```

### Revue de code

Votre PR sera revue selon ces critères :
1. **Fonctionnalité** : Le code fait-il ce qu'il doit faire ?
2. **Standards** : Le code suit-il les conventions ?
3. **Tests** : Y a-t-il des tests appropriés ?
4. **Documentation** : La documentation est-elle à jour ?
5. **Performance** : Y a-t-il des problèmes de performance ?

---

## 🐛 Reporting de bugs

### Avant de reporter un bug

1. ✅ Vérifier que le bug n'a pas déjà été reporté
2. ✅ Vérifier que vous utilisez la dernière version
3. ✅ Tenter de reproduire le bug

### Template de bug report

```markdown
**Description du bug**
[Description claire et concise du bug]

**Pour reproduire**
Étapes pour reproduire :
1. Aller sur '...'
2. Cliquer sur '...'
3. Scroller jusqu'à '...'
4. Voir l'erreur

**Comportement attendu**
[Ce qui devrait se passer]

**Comportement actuel**
[Ce qui se passe réellement]

**Screenshots**
[Si applicable, ajouter des captures d'écran]

**Environnement**
- OS: [ex. Windows 11]
- Navigateur: [ex. Chrome 120]
- Version Python: [ex. 3.11]
- Version Django: [ex. 4.2]

**Contexte additionnel**
[Toute autre information pertinente]
```

---

## 💡 Suggestions de fonctionnalités

### Template de suggestion

```markdown
**Problème lié**
[Description du problème que cette fonctionnalité résoudrait]

**Solution proposée**
[Description claire de ce que vous voulez]

**Alternatives considérées**
[Autres solutions envisagées]

**Contexte additionnel**
[Captures d'écran, mockups, etc.]
```

---

## 🎯 Priorités de contribution

### Contributions recherchées

1. **IA réelle** : Remplacer les placeholders par de vrais modèles
2. **Tests** : Augmenter la couverture de tests
3. **Performance** : Optimisations et caching
4. **UI/UX** : Améliorations d'interface
5. **Documentation** : Tutoriels, guides
6. **Internationalisation** : Support multi-langues

### Bonnes premières contributions

Issues labellées :
- `good first issue` : Bon pour débuter
- `help wanted` : Aide nécessaire
- `documentation` : Documentation uniquement

---

## 📞 Contact

- GitHub Issues : Pour bugs et suggestions
- Discussions : Pour questions générales
- Email : contact@artmix.com

---

## 🙏 Remerciements

Merci à tous les contributeurs qui aident à améliorer ArtMix !

---

**Bonne contribution ! 🚀**

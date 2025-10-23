# 🎨 ArtMix - Plateforme d'Art Génératif IA

[![Django](https://img.shields.io/badge/Django-4.2-green.svg)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![MySQL](https://img.shields.io/badge/MySQL-8.0-orange.svg)](https://www.mysql.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

ArtMix est une plateforme web interactive permettant de **découvrir, générer et personnaliser des œuvres d'art algorithmiques en temps réel** grâce à l'intelligence artificielle.

## 📋 Table des matières

- [Fonctionnalités](#-fonctionnalités)
- [Technologies utilisées](#-technologies-utilisées)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Utilisation](#-utilisation)
- [Structure du projet](#-structure-du-projet)
- [API et IA](#-api-et-ia)
- [Contribuer](#-contribuer)
- [License](#-license)

## ✨ Fonctionnalités

### 🎭 Gestion des utilisateurs
- ✅ Inscription et authentification sécurisée
- ✅ Profils personnalisables (photo, bio, préférences artistiques)
- ✅ Système de rôles (Utilisateur, Artiste, Administrateur)
- ✅ Historique complet des créations
- ✅ Dashboard personnel avec statistiques

### 🖼️ Génération d'art algorithmique
- ✅ 8 styles artistiques disponibles :
  - Abstract (Abstrait)
  - Geometric (Géométrique)
  - Surreal (Surréaliste)
  - Impressionist (Impressionniste)
  - Minimalist (Minimaliste)
  - Cyberpunk
  - Nature
  - Cosmic (Cosmique)
- ✅ Personnalisation en temps réel :
  - Choix du style
  - Ambiance/émotion
  - Complexité (1-10)
  - Couleur dominante
- ✅ Prévisualisation instantanée
- ✅ Sauvegarde et partage des créations

### 🤖 Intelligence Artificielle
- ✅ **Génération d'art** : Algorithmes génératifs pour créer des œuvres uniques
- ✅ **Recommandations personnalisées** : Suggestions de styles basées sur l'historique
- ✅ **Classification automatique** : Catégorisation des réclamations par NLP
- ✅ **Analyse d'émotions** : Détection des émotions dans les œuvres

### 🛠️ Administration
- ✅ Tableau de bord complet
- ✅ Gestion des utilisateurs et œuvres
- ✅ Système de modération
- ✅ Gestion des réclamations avec IA

## 🔧 Technologies utilisées

### Backend
- **Django 4.2** - Framework web Python
- **MySQL 8.0** - Base de données relationnelle
- **Pillow** - Manipulation d'images
- **Python 3.9+** - Langage de programmation

### Frontend
- **HTML5 / CSS3** - Structure et style
- **JavaScript (Vanilla)** - Interactivité
- **Font Awesome** - Icônes

### Infrastructure
- **XAMPP** - Serveur local Windows
- **Git** - Contrôle de version

## 📦 Installation

### Prérequis

1. **Python 3.9 ou supérieur**
   ```bash
   python --version
   ```

2. **XAMPP** (pour MySQL)
   - Télécharger depuis [apachefriends.org](https://www.apachefriends.org/)
   - Démarrer Apache et MySQL

3. **Git** (optionnel)
   ```bash
   git --version
   ```

### Étapes d'installation

#### 1. Cloner ou télécharger le projet

```bash
git clone https://github.com/votre-username/artmix.git
cd artmix
```

#### 2. Créer un environnement virtuel Python

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

#### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

#### 4. Configurer la base de données MySQL

1. Ouvrir **phpMyAdmin** : `http://localhost/phpmyadmin`
2. Créer une nouvelle base de données :
   ```sql
   CREATE DATABASE artmix_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

#### 5. Appliquer les migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

#### 6. Créer un super-utilisateur

```bash
python manage.py createsuperuser
```

Remplir les informations :
- Email : `admin@artmix.com`
- Nom : `Administrateur`
- Mot de passe : `votremotdepasse`

#### 7. Créer les dossiers média

```bash
mkdir media
mkdir media/profiles
mkdir media/artworks
mkdir media/customizations
```

#### 8. Lancer le serveur de développement

```bash
python manage.py runserver
```

Le site sera accessible à : **http://127.0.0.1:8000**

## ⚙️ Configuration

### Fichier `settings.py`

Les paramètres principaux sont dans `artmix/settings.py` :

```python
# Base de données MySQL
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'artmix_db',
        'USER': 'root',
        'PASSWORD': '',  # Modifier si vous avez un mot de passe
        'HOST': 'localhost',
        'PORT': '3306',
    }
}

# Fichiers statiques
STATIC_URL = '/static/'
MEDIA_URL = '/media/'

# Langue et fuseau horaire
LANGUAGE_CODE = 'fr-fr'
TIME_ZONE = 'Europe/Paris'
```

### Variables d'environnement (Optionnel)

Créer un fichier `.env` à la racine :

```env
SECRET_KEY=votre-clé-secrète-django
DEBUG=True
DB_NAME=artmix_db
DB_USER=root
DB_PASSWORD=
DB_HOST=localhost
DB_PORT=3306
```

## 🚀 Utilisation

### Interface utilisateur

1. **Page d'accueil** : `http://127.0.0.1:8000/`
   - Découvrir les œuvres récentes
   - Voir les statistiques de la plateforme

2. **Inscription** : `http://127.0.0.1:8000/register/`
   - Créer un compte utilisateur

3. **Générateur d'art** : `http://127.0.0.1:8000/art/generator/`
   - Créer des œuvres personnalisées
   - Ajuster les paramètres en temps réel

4. **Profil** : `http://127.0.0.1:8000/profile/`
   - Voir son historique
   - Gérer ses préférences

5. **Galerie** : `http://127.0.0.1:8000/gallery/`
   - Parcourir toutes les œuvres
   - Filtrer par style

### Interface administrateur

1. **Panneau Django Admin** : `http://127.0.0.1:8000/admin/`
   - Gestion complète de la base de données

2. **Dashboard Admin** : `http://127.0.0.1:8000/admin/dashboard/`
   - Statistiques en temps réel
   - Gestion des réclamations
   - Modération des contenus

## 📁 Structure du projet

```
artmix/
│
├── artmix/                     # Configuration du projet Django
│   ├── __init__.py
│   ├── settings.py            # Paramètres principaux
│   ├── urls.py                # URLs principales
│   ├── wsgi.py                # Configuration WSGI
│   └── asgi.py                # Configuration ASGI
│
├── artmix_app/                # Application principale
│   ├── models.py              # Modèles de données (User, Artwork, etc.)
│   ├── views.py               # Vues et logique métier
│   ├── urls.py                # Routes de l'application
│   ├── admin.py               # Configuration admin Django
│   └── ai_engine.py           # Moteur IA (placeholders)
│
├── templates/                 # Templates HTML
│   ├── base.html              # Template de base
│   ├── index.html             # Page d'accueil
│   ├── art_generator.html     # Générateur d'art
│   ├── profile.html           # Profil utilisateur
│   ├── login.html             # Connexion
│   ├── register.html          # Inscription
│   ├── admin_dashboard.html   # Dashboard admin
│   └── reclamation.html       # Formulaire de réclamation
│
├── static/                    # Fichiers statiques
│   ├── css/
│   │   └── style.css          # Styles CSS
│   └── js/
│       └── main.js            # JavaScript
│
├── media/                     # Fichiers uploadés
│   ├── profiles/              # Photos de profil
│   ├── artworks/              # Œuvres d'art
│   └── customizations/        # Personnalisations
│
├── manage.py                  # Script de gestion Django
├── requirements.txt           # Dépendances Python
└── README.md                  # Documentation
```

## 🧠 API et IA

### Endpoints API (AJAX)

#### Générer une œuvre
```javascript
POST /api/generate/
{
    "titre": "Mon œuvre",
    "style": "abstract",
    "mood": "calm",
    "complexity": 5,
    "color": "blue"
}
```

#### Personnaliser une œuvre
```javascript
POST /api/customize/<artwork_id>/
{
    "brightness": 1.2,
    "contrast": 1.1,
    "saturation": 0.9,
    "filter": "blur"
}
```

### Fonctions IA (Placeholders)

#### 1. Génération d'art
```python
from artmix_app.ai_engine import generate_art

image = generate_art(
    style='abstract',
    color='blue',
    mood='calm',
    complexity=5
)
```

#### 2. Recommandations
```python
from artmix_app.ai_engine import suggest_styles_for_user

recommendations = suggest_styles_for_user(user)
# Retourne une liste de styles recommandés avec scores
```

#### 3. Classification de réclamations
```python
from artmix_app.ai_engine import categorize_complaint

category = categorize_complaint("Le site ne charge pas les images")
# Retourne : 'bug', 'abus', 'amelioration', ou 'autre'
```

### Intégration future de vrais modèles IA

Les fonctions actuelles sont des **placeholders**. Pour intégrer de vrais modèles :

1. **Génération d'images** : Stable Diffusion, DALL-E, Midjourney API
2. **Recommandations** : Collaborative filtering, système de recommandation ML
3. **NLP** : BERT, GPT pour classification de texte

## 🐛 Dépannage

### Erreur de connexion MySQL

```
django.db.utils.OperationalError: (2003, "Can't connect to MySQL server")
```

**Solution** : Vérifier que MySQL est démarré dans XAMPP.

### Erreur d'import Pillow

```
ModuleNotFoundError: No module named 'PIL'
```

**Solution** :
```bash
pip install Pillow
```

### Images non affichées

**Solution** : Vérifier que les dossiers `media/` existent et que `DEBUG=True` dans `settings.py`.

## 🤝 Contribuer

Les contributions sont les bienvenues ! Pour contribuer :

1. Fork le projet
2. Créer une branche (`git checkout -b feature/NouvelleFonctionnalite`)
3. Commit les changements (`git commit -m 'Ajout nouvelle fonctionnalité'`)
4. Push vers la branche (`git push origin feature/NouvelleFonctionnalite`)
5. Ouvrir une Pull Request

## 📄 License

Ce projet est sous licence **MIT**. Voir le fichier `LICENSE` pour plus de détails.

## 👨‍💻 Auteur

**ArtMix Team**
- GitHub: [@votre-username](https://github.com/votre-username)
- Email: contact@artmix.com

## 🙏 Remerciements

- Django pour le framework robuste
- Pillow pour la manipulation d'images
- Font Awesome pour les icônes
- La communauté open-source

---

**⭐ N'oubliez pas de mettre une étoile si ce projet vous plaît !**

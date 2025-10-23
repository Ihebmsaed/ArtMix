# 🚀 Guide de Démarrage Rapide - ArtMix

## Installation Express (5 minutes)

### ✅ Prérequis
1. **Python 3.9+** installé
2. **XAMPP** installé et MySQL démarré
3. **Connexion Internet** pour installer les dépendances

---

## 📝 Méthode 1 : Script Automatique (Recommandé)

### Windows
```bash
# Double-cliquez sur start.bat
# Choisissez l'option 6 (Tout faire)
```

---

## 📝 Méthode 2 : Installation Manuelle

### 1️⃣ Créer l'environnement virtuel
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

### 2️⃣ Installer les dépendances
```bash
pip install -r requirements.txt
```

### 3️⃣ Créer la base de données
Ouvrir phpMyAdmin : http://localhost/phpmyadmin
```sql
CREATE DATABASE artmix_db CHARACTER SET utf8mb4;
```

### 4️⃣ Appliquer les migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Créer un super-utilisateur
```bash
python manage.py createsuperuser
```
- Email: `admin@artmix.com`
- Nom: `Admin`
- Mot de passe: `admin123` (ou votre choix)

### 6️⃣ (Optionnel) Ajouter des données de test
```bash
python manage.py shell < seed_data.py
```

### 7️⃣ Lancer le serveur
```bash
python manage.py runserver
```

Accéder au site : **http://127.0.0.1:8000**

---

## 🔑 Comptes de Test (après seed_data.py)

| Rôle | Email | Mot de passe |
|------|-------|--------------|
| Admin | admin@artmix.com | admin123 |
| Artiste | jean.dupont@example.com | password123 |
| Utilisateur | alice@example.com | password123 |

---

## 📍 URLs Principales

- **Accueil** : http://127.0.0.1:8000/
- **Inscription** : http://127.0.0.1:8000/register/
- **Connexion** : http://127.0.0.1:8000/login/
- **Générateur** : http://127.0.0.1:8000/art/generator/
- **Galerie** : http://127.0.0.1:8000/gallery/
- **Profil** : http://127.0.0.1:8000/profile/
- **Admin Django** : http://127.0.0.1:8000/admin/
- **Dashboard Admin** : http://127.0.0.1:8000/admin/dashboard/

---

## 🐛 Dépannage Rapide

### Erreur MySQL
```
django.db.utils.OperationalError: (2003, "Can't connect to MySQL server")
```
**Solution** : Démarrer MySQL dans XAMPP Control Panel

### Erreur Pillow
```
ModuleNotFoundError: No module named 'PIL'
```
**Solution** : `pip install Pillow`

### Images non affichées
**Solution** : Vérifier que `DEBUG=True` dans settings.py

---

## 🎨 Premier Test

1. Connectez-vous avec un compte
2. Allez sur **Générateur d'art**
3. Choisissez vos paramètres :
   - Style : Abstract
   - Ambiance : Calm
   - Complexité : 5
4. Cliquez sur **Générer l'œuvre**
5. Admirez votre création ! 🎉

---

## 📚 Documentation Complète

Consultez **README.md** pour la documentation détaillée.

---

## 🆘 Support

En cas de problème :
1. Vérifier les logs : Terminal où le serveur tourne
2. Vérifier MySQL : XAMPP Control Panel
3. Consulter README.md
4. Créer une issue sur GitHub

---

**Bon développement ! 🚀**

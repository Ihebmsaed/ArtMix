# 🚀 Guide de Déploiement ArtMix

## 📋 Checklist Avant Déploiement

- [ ] Tests complets effectués en local
- [ ] Base de données de production créée
- [ ] Variables d'environnement configurées
- [ ] Fichiers statiques collectés
- [ ] SECRET_KEY modifiée
- [ ] DEBUG=False
- [ ] ALLOWED_HOSTS configuré

---

## 🔧 Configuration Production

### 1. Modifier `settings.py`

```python
# Mode production
DEBUG = False

# Hôtes autorisés
ALLOWED_HOSTS = ['votre-domaine.com', 'www.votre-domaine.com']

# Nouvelle SECRET_KEY (générer avec Django)
SECRET_KEY = 'votre-nouvelle-cle-secrete-unique'

# Sécurité
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
```

### 2. Base de données production

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.environ.get('DB_NAME'),
        'USER': os.environ.get('DB_USER'),
        'PASSWORD': os.environ.get('DB_PASSWORD'),
        'HOST': os.environ.get('DB_HOST'),
        'PORT': os.environ.get('DB_PORT', '3306'),
        'OPTIONS': {
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
            'charset': 'utf8mb4',
        },
    }
}
```

---

## 🌐 Déploiement sur différentes plateformes

### Option 1 : Heroku

#### Installation
```bash
# Installer Heroku CLI
heroku login

# Créer l'application
heroku create nom-de-votre-app

# Ajouter MySQL addon
heroku addons:create cleardb:ignite

# Variables d'environnement
heroku config:set SECRET_KEY='votre-cle'
heroku config:set DEBUG=False
```

#### Fichiers requis

**Procfile**
```
web: gunicorn artmix.wsgi --log-file -
```

**runtime.txt**
```
python-3.11.5
```

#### Déploiement
```bash
git push heroku main
heroku run python manage.py migrate
heroku run python manage.py createsuperuser
```

---

### Option 2 : PythonAnywhere

1. Créer un compte sur PythonAnywhere.com
2. Upload du code via Git ou interface web
3. Configuration de la web app :
   - Framework : Django
   - Version Python : 3.11
   - Code source : /home/username/artmix
4. Configuration de la base de données MySQL
5. Collecte des fichiers statiques

```bash
python manage.py collectstatic
```

---

### Option 3 : VPS (Digital Ocean, AWS, etc.)

#### Prérequis serveur
```bash
# Mise à jour système
sudo apt update && sudo apt upgrade -y

# Installation Python et dépendances
sudo apt install python3.11 python3-pip python3-venv
sudo apt install mysql-server nginx

# Installation Gunicorn et supervisor
pip install gunicorn
sudo apt install supervisor
```

#### Configuration Nginx

**/etc/nginx/sites-available/artmix**
```nginx
server {
    listen 80;
    server_name votre-domaine.com;
    
    location /static/ {
        alias /home/user/artmix/staticfiles/;
    }
    
    location /media/ {
        alias /home/user/artmix/media/;
    }
    
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

#### Configuration Supervisor

**/etc/supervisor/conf.d/artmix.conf**
```ini
[program:artmix]
directory=/home/user/artmix
command=/home/user/artmix/venv/bin/gunicorn artmix.wsgi:application --bind 127.0.0.1:8000
user=www-data
autostart=true
autorestart=true
stderr_logfile=/var/log/artmix/err.log
stdout_logfile=/var/log/artmix/out.log
```

#### Commandes
```bash
# Activer le site
sudo ln -s /etc/nginx/sites-available/artmix /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx

# Démarrer supervisor
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start artmix
```

---

## 🔒 Sécurité Production

### 1. Génération d'une nouvelle SECRET_KEY
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

### 2. Variables d'environnement
Utiliser `python-decouple` ou variables système :

```python
from decouple import config

SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)
```

### 3. HTTPS/SSL
- Obtenir certificat SSL (Let's Encrypt gratuit)
- Configurer Nginx pour HTTPS
- Redirection automatique HTTP → HTTPS

### 4. Backups automatiques
```bash
# Script de backup MySQL
mysqldump -u user -p artmix_db > backup_$(date +%Y%m%d).sql

# Automatiser avec cron
0 2 * * * /path/to/backup_script.sh
```

---

## 📊 Monitoring

### Logs
```bash
# Logs Django
tail -f /var/log/artmix/err.log

# Logs Nginx
tail -f /var/log/nginx/error.log

# Logs MySQL
tail -f /var/log/mysql/error.log
```

### Performance
- Installer **Django Debug Toolbar** (dev uniquement)
- Utiliser **Sentry** pour tracking d'erreurs
- Mettre en place **Redis** pour cache

---

## 🔄 Mise à jour de l'application

```bash
# Sur le serveur
cd /path/to/artmix
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
sudo supervisorctl restart artmix
```

---

## 📈 Optimisations

### Cache
```python
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}
```

### Compression
```python
MIDDLEWARE = [
    'django.middleware.gzip.GZipMiddleware',
    # ... autres middleware
]
```

### CDN pour fichiers statiques
- Utiliser AWS S3 ou Cloudflare
- Configuration Django-Storages

---

## ✅ Tests Post-Déploiement

- [ ] Page d'accueil accessible
- [ ] Inscription fonctionnelle
- [ ] Connexion fonctionnelle
- [ ] Génération d'art opérationnelle
- [ ] Upload d'images OK
- [ ] Admin accessible
- [ ] HTTPS actif
- [ ] Performances acceptables

---

## 🆘 Dépannage Production

### Site inaccessible
```bash
# Vérifier Nginx
sudo systemctl status nginx
sudo nginx -t

# Vérifier Gunicorn
sudo supervisorctl status artmix
```

### Erreur 500
```bash
# Activer temporairement DEBUG
# Vérifier les logs
tail -f /var/log/artmix/err.log
```

### Images non affichées
```bash
# Vérifier permissions
sudo chown -R www-data:www-data /path/to/media
sudo chmod -R 755 /path/to/media
```

---

## 📞 Support

Pour toute question sur le déploiement :
- Documentation Django : https://docs.djangoproject.com/
- GitHub Issues : https://github.com/votre-repo/issues

---

**Bon déploiement ! 🚀**

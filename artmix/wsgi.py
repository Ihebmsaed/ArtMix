"""
Configuration WSGI pour le projet artmix.
Expose l'application WSGI comme une variable au niveau du module nommée ``application``.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'artmix.settings')

application = get_wsgi_application()

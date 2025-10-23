"""
Configuration ASGI pour le projet artmix.
Permet de gérer les connexions WebSocket pour les fonctionnalités en temps réel.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'artmix.settings')

application = get_asgi_application()

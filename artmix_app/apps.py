"""
Configuration de l'application ArtMix.
"""

from django.apps import AppConfig


class ArtmixAppConfig(AppConfig):
    """Configuration de l'application artmix_app"""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'artmix_app'
    verbose_name = 'ArtMix - Plateforme d\'Art Génératif'

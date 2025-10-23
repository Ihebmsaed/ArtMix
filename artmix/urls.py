"""
Configuration des URLs principales du projet ArtMix.
Regroupe toutes les routes de l'application et du panneau d'administration.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Interface d'administration Django
    path('admin/', admin.site.urls),
    
    # API REST pour React
    path('', include('artmix_app.api_urls')),
    
    # Routes de l'application principale artmix_app (Django templates - optionnel)
    path('classic/', include('artmix_app.urls')),
]

# Configuration pour servir les fichiers média en développement
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

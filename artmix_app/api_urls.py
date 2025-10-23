"""
URLs de l'API REST pour React.
Configure tous les endpoints disponibles pour le frontend.
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

from .api_views import (
    # Auth
    register_user, login_user, logout_user, current_user,
    
    # ViewSets
    UserViewSet, ArtworkViewSet, CustomizationViewSet, ComplaintViewSet,
    
    # Admin & AI
    admin_dashboard, get_recommendations, analyze_artwork_emotion
)

# Router pour les ViewSets
router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'artworks', ArtworkViewSet, basename='artwork')
router.register(r'customizations', CustomizationViewSet, basename='customization')
router.register(r'complaints', ComplaintViewSet, basename='complaint')

# URLs de l'API
api_urlpatterns = [
    # Authentification JWT
    path('auth/register/', register_user, name='api-register'),
    path('auth/login/', login_user, name='api-login'),
    path('auth/logout/', logout_user, name='api-logout'),
    path('auth/me/', current_user, name='api-current-user'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    
    # Admin Dashboard
    path('admin/dashboard/', admin_dashboard, name='api-admin-dashboard'),
    
    # AI Features
    path('ai/recommendations/', get_recommendations, name='api-recommendations'),
    path('ai/analyze-emotion/', analyze_artwork_emotion, name='api-analyze-emotion'),
    
    # ViewSets routes (auto-générées)
    path('', include(router.urls)),
]

urlpatterns = [
    path('api/', include(api_urlpatterns)),
]

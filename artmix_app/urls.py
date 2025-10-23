"""
Configuration des URLs pour l'application ArtMix.
Définit toutes les routes de l'application.
"""

from django.urls import path
from . import views

urlpatterns = [
    # Page d'accueil
    path('', views.index, name='index'),
    
    # Authentification
    path('register/', views.user_register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    # Profil utilisateur
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
    
    # Générateur d'art
    path('art/generator/', views.art_generator, name='art_generator'),
    path('api/generate/', views.generate_artwork_api, name='generate_artwork_api'),
    
    # Œuvres
    path('artwork/<int:artwork_id>/', views.artwork_detail, name='artwork_detail'),
    path('api/customize/<int:artwork_id>/', views.customize_artwork_api, name='customize_artwork_api'),
    path('gallery/', views.gallery, name='gallery'),
    
    # Réclamations
    path('complaint/submit/', views.submit_complaint, name='submit_complaint'),
    path('complaint/my/', views.my_complaints, name='my_complaints'),
    
    # Administration
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/complaint/<int:complaint_id>/process/', views.admin_process_complaint, name='admin_process_complaint'),
]

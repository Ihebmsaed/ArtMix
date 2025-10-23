"""
Vues (Views) pour l'application ArtMix.
Gère toutes les requêtes HTTP et la logique métier.
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_POST
from django.db.models import Count, Q
from django.utils import timezone
from datetime import timedelta
import json

from .models import User, Artwork, Customization, Complaint
from .ai_engine import (
    generate_art, save_generated_art, suggest_styles_for_user,
    categorize_complaint, generate_variations, analyze_emotion
)


# ==================== PAGE D'ACCUEIL ====================
def index(request):
    """
    Page d'accueil : affiche les œuvres récentes et les recommandations.
    """
    # Récupération des œuvres récentes (les 12 dernières)
    recent_artworks = Artwork.objects.all()[:12]
    
    # Statistiques générales
    total_artworks = Artwork.objects.count()
    total_users = User.objects.filter(role='utilisateur').count()
    
    # Recommandations si l'utilisateur est connecté
    recommendations = []
    if request.user.is_authenticated:
        recommendations = suggest_styles_for_user(request.user)
    
    context = {
        'artworks': recent_artworks,
        'total_artworks': total_artworks,
        'total_users': total_users,
        'recommendations': recommendations,
    }
    
    return render(request, 'index.html', context)


# ==================== AUTHENTIFICATION ====================
def user_register(request):
    """Inscription d'un nouvel utilisateur"""
    if request.method == 'POST':
        nom = request.POST.get('nom')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        
        # Validation
        if password != password_confirm:
            messages.error(request, "Les mots de passe ne correspondent pas.")
            return render(request, 'register.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, "Cet email est déjà utilisé.")
            return render(request, 'register.html')
        
        # Création de l'utilisateur
        user = User.objects.create_user(
            email=email,
            nom=nom,
            password=password,
            role='utilisateur'
        )
        
        messages.success(request, "Compte créé avec succès ! Vous pouvez maintenant vous connecter.")
        return redirect('login')
    
    return render(request, 'register.html')


def user_login(request):
    """Connexion utilisateur"""
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        user = authenticate(request, email=email, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f"Bienvenue, {user.nom} !")
            return redirect('index')
        else:
            messages.error(request, "Email ou mot de passe incorrect.")
    
    return render(request, 'login.html')


@login_required
def user_logout(request):
    """Déconnexion utilisateur"""
    logout(request)
    messages.info(request, "Vous avez été déconnecté.")
    return redirect('index')


# ==================== PROFIL UTILISATEUR ====================
@login_required
def profile(request):
    """Page de profil utilisateur"""
    user = request.user
    
    # Statistiques de l'utilisateur
    user_artworks = user.artworks.all()
    user_customizations = user.customizations.all()
    user_complaints = user.complaints.all()
    
    # Œuvres récentes (7 derniers jours)
    seven_days_ago = timezone.now() - timedelta(days=7)
    recent_count = user.artworks.filter(date_creation__gte=seven_days_ago).count()
    
    context = {
        'user': user,
        'artworks': user_artworks[:6],  # 6 dernières œuvres
        'total_artworks': user_artworks.count(),
        'total_customizations': user_customizations.count(),
        'total_complaints': user_complaints.count(),
        'recent_count': recent_count,
    }
    
    return render(request, 'profile.html', context)


@login_required
def profile_edit(request):
    """Modification du profil utilisateur"""
    if request.method == 'POST':
        user = request.user
        
        user.nom = request.POST.get('nom', user.nom)
        user.bio = request.POST.get('bio', user.bio)
        
        # Gestion de la photo de profil
        if 'photo' in request.FILES:
            user.photo = request.FILES['photo']
        
        # Gestion des préférences (JSON)
        preferences_str = request.POST.get('preferences', '')
        if preferences_str:
            styles = [s.strip() for s in preferences_str.split(',')]
            user.preferences = {'styles': styles}
        
        user.save()
        messages.success(request, "Profil mis à jour avec succès !")
        return redirect('profile')
    
    return render(request, 'profile_edit.html')


# ==================== GÉNÉRATEUR D'ART ====================
@login_required
def art_generator(request):
    """Interface de génération d'œuvres d'art"""
    # Recommandations de styles pour l'utilisateur
    recommendations = suggest_styles_for_user(request.user)
    
    context = {
        'recommendations': recommendations,
    }
    
    return render(request, 'art_generator.html', context)


@login_required
@require_POST
def generate_artwork_api(request):
    """
    API pour générer une œuvre d'art (appel AJAX).
    Retourne l'URL de l'image générée en JSON.
    """
    try:
        # Récupération des paramètres
        data = json.loads(request.body)
        style = data.get('style', 'abstract')
        color = data.get('color', 'random')
        mood = data.get('mood', 'neutral')
        complexity = int(data.get('complexity', 5))
        titre = data.get('titre', f'Œuvre {style} - {timezone.now().strftime("%Y%m%d%H%M%S")}')
        
        # Génération de l'œuvre via l'IA
        image = generate_art(
            style=style,
            color=color,
            mood=mood,
            complexity=complexity
        )
        
        # Sauvegarde de l'œuvre
        filename = f"{request.user.id}_{timezone.now().timestamp()}.png"
        image_file = save_generated_art(image, filename)
        
        # Création de l'enregistrement en base de données
        artwork = Artwork.objects.create(
            titre=titre,
            image=image_file,
            description=f"Œuvre générée avec le style {style}, ambiance {mood}",
            style=style,
            createur=request.user,
            parametres_generation={
                'style': style,
                'color': color,
                'mood': mood,
                'complexity': complexity
            }
        )
        
        return JsonResponse({
            'success': True,
            'artwork_id': artwork.id,
            'image_url': artwork.image.url,
            'titre': artwork.titre,
        })
    
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=400)


# ==================== DÉTAIL D'UNE ŒUVRE ====================
def artwork_detail(request, artwork_id):
    """Page de détail d'une œuvre avec possibilité de personnalisation"""
    artwork = get_object_or_404(Artwork, id=artwork_id)
    
    # Personnalisations existantes pour cette œuvre
    customizations = artwork.customizations.all()[:5]
    
    context = {
        'artwork': artwork,
        'customizations': customizations,
    }
    
    return render(request, 'artwork_detail.html', context)


@login_required
@require_POST
def customize_artwork_api(request, artwork_id):
    """
    API pour personnaliser une œuvre existante.
    """
    try:
        artwork = get_object_or_404(Artwork, id=artwork_id)
        
        # Récupération des paramètres de personnalisation
        data = json.loads(request.body)
        parametres = {
            'brightness': data.get('brightness', 1.0),
            'contrast': data.get('contrast', 1.0),
            'saturation': data.get('saturation', 1.0),
            'filter': data.get('filter', 'none'),
        }
        
        # Sauvegarde de la personnalisation
        customization = Customization.objects.create(
            oeuvre=artwork,
            utilisateur=request.user,
            parametres=parametres
        )
        
        return JsonResponse({
            'success': True,
            'customization_id': customization.id,
            'message': 'Personnalisation enregistrée !'
        })
    
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=400)


# ==================== GALERIE ====================
def gallery(request):
    """Galerie de toutes les œuvres avec filtres"""
    artworks = Artwork.objects.all()
    
    # Filtrage par style
    style_filter = request.GET.get('style')
    if style_filter:
        artworks = artworks.filter(style=style_filter)
    
    # Recherche par titre/description
    search_query = request.GET.get('search')
    if search_query:
        artworks = artworks.filter(
            Q(titre__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    # Tri
    sort_by = request.GET.get('sort', '-date_creation')
    artworks = artworks.order_by(sort_by)
    
    context = {
        'artworks': artworks,
        'style_filter': style_filter,
        'search_query': search_query,
        'styles': Artwork.STYLE_CHOICES,
    }
    
    return render(request, 'gallery.html', context)


# ==================== RÉCLAMATIONS ====================
@login_required
def submit_complaint(request):
    """Page de soumission d'une réclamation"""
    if request.method == 'POST':
        sujet = request.POST.get('sujet')
        description = request.POST.get('description')
        
        # Catégorisation automatique via l'IA
        full_text = f"{sujet} {description}"
        categorie = categorize_complaint(full_text)
        
        # Création de la réclamation
        complaint = Complaint.objects.create(
            utilisateur=request.user,
            sujet=sujet,
            description=description,
            categorie_ia=categorie,
            statut='en_attente'
        )
        
        messages.success(request, "Votre réclamation a été envoyée. Elle sera traitée rapidement.")
        return redirect('profile')
    
    return render(request, 'reclamation.html')


@login_required
def my_complaints(request):
    """Liste des réclamations de l'utilisateur"""
    complaints = request.user.complaints.all()
    
    context = {
        'complaints': complaints,
    }
    
    return render(request, 'my_complaints.html', context)


# ==================== ADMINISTRATION ====================
@login_required
def admin_dashboard(request):
    """Tableau de bord administrateur (réservé aux admins)"""
    if request.user.role != 'administrateur':
        messages.error(request, "Accès refusé. Zone réservée aux administrateurs.")
        return redirect('index')
    
    # Statistiques globales
    total_users = User.objects.count()
    total_artworks = Artwork.objects.count()
    total_complaints = Complaint.objects.count()
    pending_complaints = Complaint.objects.filter(statut='en_attente').count()
    
    # Utilisateurs récents
    recent_users = User.objects.order_by('-date_inscription')[:5]
    
    # Œuvres récentes
    recent_artworks = Artwork.objects.order_by('-date_creation')[:5]
    
    # Réclamations en attente
    pending_complaints_list = Complaint.objects.filter(statut='en_attente')[:10]
    
    # Activité par style
    artworks_by_style = Artwork.objects.values('style').annotate(count=Count('id'))
    
    context = {
        'total_users': total_users,
        'total_artworks': total_artworks,
        'total_complaints': total_complaints,
        'pending_complaints': pending_complaints,
        'recent_users': recent_users,
        'recent_artworks': recent_artworks,
        'pending_complaints_list': pending_complaints_list,
        'artworks_by_style': artworks_by_style,
    }
    
    return render(request, 'admin_dashboard.html', context)


@login_required
@require_POST
def admin_process_complaint(request, complaint_id):
    """Traitement d'une réclamation par l'admin"""
    if request.user.role != 'administrateur':
        return JsonResponse({'success': False, 'error': 'Non autorisé'}, status=403)
    
    complaint = get_object_or_404(Complaint, id=complaint_id)
    
    action = request.POST.get('action')
    reponse = request.POST.get('reponse', '')
    
    if action == 'traiter':
        complaint.statut = 'traite'
        complaint.reponse_admin = reponse
        complaint.save()
        messages.success(request, "Réclamation traitée avec succès.")
    elif action == 'rejeter':
        complaint.statut = 'rejete'
        complaint.reponse_admin = reponse
        complaint.save()
        messages.info(request, "Réclamation rejetée.")
    
    return redirect('admin_dashboard')

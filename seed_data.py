"""
Script de données de test pour ArtMix
Remplit la base de données avec des données fictives pour tester l'application

Usage: python manage.py shell < seed_data.py
"""

from artmix_app.models import User, Artwork, Customization, Complaint
from artmix_app.ai_engine import generate_art, save_generated_art, categorize_complaint
from django.utils import timezone
import random

print("🌱 Démarrage du seeding de la base de données ArtMix...")

# ==================== CRÉATION DES UTILISATEURS ====================
print("\n📝 Création des utilisateurs...")

# Admin
admin, created = User.objects.get_or_create(
    email='admin@artmix.com',
    defaults={
        'nom': 'Administrateur ArtMix',
        'role': 'administrateur',
        'bio': 'Administrateur principal de la plateforme ArtMix',
        'preferences': {'styles': ['abstract', 'geometric', 'cosmic']},
        'is_staff': True,
        'is_superuser': True,
    }
)
if created:
    admin.set_password('admin123')
    admin.save()
    print(f"✅ Admin créé: {admin.email}")
else:
    print(f"ℹ️  Admin existant: {admin.email}")

# Artistes
artistes_data = [
    {
        'email': 'jean.dupont@example.com',
        'nom': 'Jean Dupont',
        'bio': 'Artiste passionné par l\'art abstrait et les formes géométriques',
        'preferences': {'styles': ['abstract', 'geometric']},
    },
    {
        'email': 'marie.martin@example.com',
        'nom': 'Marie Martin',
        'bio': 'Créatrice d\'univers surréalistes et cosmiques',
        'preferences': {'styles': ['surreal', 'cosmic', 'nature']},
    },
    {
        'email': 'pierre.bernard@example.com',
        'nom': 'Pierre Bernard',
        'bio': 'Minimaliste dans l\'âme, amateur de simplicité',
        'preferences': {'styles': ['minimalist', 'impressionist']},
    },
]

artistes = []
for data in artistes_data:
    user, created = User.objects.get_or_create(
        email=data['email'],
        defaults={
            'nom': data['nom'],
            'role': 'artiste',
            'bio': data['bio'],
            'preferences': data['preferences'],
        }
    )
    if created:
        user.set_password('password123')
        user.save()
        print(f"✅ Artiste créé: {user.nom}")
    else:
        print(f"ℹ️  Artiste existant: {user.nom}")
    artistes.append(user)

# Utilisateurs standard
utilisateurs_data = [
    {
        'email': 'alice@example.com',
        'nom': 'Alice Wonderland',
        'preferences': {'styles': ['surreal', 'cosmic']},
    },
    {
        'email': 'bob@example.com',
        'nom': 'Bob le Créatif',
        'preferences': {'styles': ['cyberpunk', 'geometric']},
    },
]

utilisateurs = []
for data in utilisateurs_data:
    user, created = User.objects.get_or_create(
        email=data['email'],
        defaults={
            'nom': data['nom'],
            'role': 'utilisateur',
            'preferences': data['preferences'],
        }
    )
    if created:
        user.set_password('password123')
        user.save()
        print(f"✅ Utilisateur créé: {user.nom}")
    else:
        print(f"ℹ️  Utilisateur existant: {user.nom}")
    utilisateurs.append(user)

# ==================== CRÉATION DES ŒUVRES ====================
print("\n🎨 Génération des œuvres d'art...")

styles = ['abstract', 'geometric', 'surreal', 'impressionist', 'minimalist', 'cyberpunk', 'nature', 'cosmic']
moods = ['calm', 'energetic', 'dark', 'nature', 'cosmic', 'neutral']
colors = ['random', 'blue', 'red', 'green', 'purple', 'orange', 'yellow']

all_users = artistes + utilisateurs
oeuvres = []

for i in range(20):
    style = random.choice(styles)
    mood = random.choice(moods)
    color = random.choice(colors)
    complexity = random.randint(3, 8)
    createur = random.choice(all_users)
    
    # Génération de l'image
    try:
        image = generate_art(
            style=style,
            color=color,
            mood=mood,
            complexity=complexity
        )
        
        filename = f"seed_{i}_{style}_{timezone.now().timestamp()}.png"
        image_file = save_generated_art(image, filename)
        
        # Création de l'œuvre
        artwork = Artwork.objects.create(
            titre=f"Œuvre {style.title()} #{i+1}",
            image=image_file,
            description=f"Une magnifique création {style} avec une ambiance {mood}",
            style=style,
            createur=createur,
            parametres_generation={
                'style': style,
                'color': color,
                'mood': mood,
                'complexity': complexity
            }
        )
        oeuvres.append(artwork)
        print(f"✅ Œuvre créée: {artwork.titre} par {createur.nom}")
    except Exception as e:
        print(f"❌ Erreur lors de la création de l'œuvre {i+1}: {e}")

# ==================== CRÉATION DES PERSONNALISATIONS ====================
print("\n🎭 Création des personnalisations...")

for _ in range(10):
    if oeuvres:
        artwork = random.choice(oeuvres)
        user = random.choice(all_users)
        
        customization = Customization.objects.create(
            oeuvre=artwork,
            utilisateur=user,
            parametres={
                'brightness': round(random.uniform(0.8, 1.2), 2),
                'contrast': round(random.uniform(0.9, 1.3), 2),
                'saturation': round(random.uniform(0.7, 1.2), 2),
                'filter': random.choice(['none', 'blur', 'sharpen', 'vintage']),
            }
        )
        print(f"✅ Personnalisation créée pour '{artwork.titre}' par {user.nom}")

# ==================== CRÉATION DES RÉCLAMATIONS ====================
print("\n📩 Création des réclamations...")

reclamations_data = [
    {
        'sujet': 'Problème de chargement des images',
        'description': 'Les images ne se chargent pas correctement sur la galerie. Erreur 404.',
        'statut': 'en_attente',
    },
    {
        'sujet': 'Contenu inapproprié',
        'description': 'Une œuvre contient du contenu offensant et devrait être supprimée.',
        'statut': 'en_cours',
    },
    {
        'sujet': 'Suggestion d\'amélioration',
        'description': 'Il serait bien d\'ajouter un filtre par couleur dominante dans la galerie.',
        'statut': 'en_attente',
    },
    {
        'sujet': 'Bug lors de la génération',
        'description': 'L\'application plante quand je génère une œuvre avec complexité 10.',
        'statut': 'traite',
    },
]

for data in reclamations_data:
    user = random.choice(all_users)
    full_text = f"{data['sujet']} {data['description']}"
    categorie = categorize_complaint(full_text)
    
    complaint = Complaint.objects.create(
        utilisateur=user,
        sujet=data['sujet'],
        description=data['description'],
        statut=data['statut'],
        categorie_ia=categorie,
    )
    
    if data['statut'] == 'traite':
        complaint.reponse_admin = "Merci pour votre signalement. Le problème a été résolu."
        complaint.save()
    
    print(f"✅ Réclamation créée: {data['sujet']} (catégorie: {categorie})")

# ==================== RÉSUMÉ ====================
print("\n" + "="*60)
print("✨ SEEDING TERMINÉ AVEC SUCCÈS !")
print("="*60)
print(f"👥 Utilisateurs créés: {User.objects.count()}")
print(f"🎨 Œuvres créées: {Artwork.objects.count()}")
print(f"🎭 Personnalisations créées: {Customization.objects.count()}")
print(f"📩 Réclamations créées: {Complaint.objects.count()}")
print("\n📌 Comptes de test:")
print("   Admin: admin@artmix.com / admin123")
print("   Artiste: jean.dupont@example.com / password123")
print("   Utilisateur: alice@example.com / password123")
print("\n🚀 Vous pouvez maintenant tester l'application !")
print("="*60)

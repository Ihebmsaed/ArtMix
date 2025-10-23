"""
Modèles de données pour la plateforme ArtMix.

Ce fichier contient tous les modèles ORM Django :
- User : Utilisateur avec système de rôles
- Artwork : Œuvre d'art générée
- Customization : Personnalisation d'une œuvre par un utilisateur
- Complaint : Réclamation utilisateur avec catégorisation IA
"""

from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone
import json


# ==================== GESTIONNAIRE D'UTILISATEURS ====================
class UserManager(BaseUserManager):
    """
    Gestionnaire personnalisé pour le modèle User.
    Permet de créer des utilisateurs et des super-utilisateurs.
    """
    
    def create_user(self, email, nom, password=None, **extra_fields):
        """Crée et sauvegarde un utilisateur standard"""
        if not email:
            raise ValueError("L'email est obligatoire")
        if not nom:
            raise ValueError("Le nom est obligatoire")
        
        email = self.normalize_email(email)
        user = self.model(email=email, nom=nom, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, nom, password=None, **extra_fields):
        """Crée et sauvegarde un super-utilisateur (administrateur)"""
        extra_fields.setdefault('role', 'administrateur')
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        
        return self.create_user(email, nom, password, **extra_fields)


# ==================== MODÈLE UTILISATEUR ====================
class User(AbstractBaseUser, PermissionsMixin):
    """
    Modèle utilisateur personnalisé pour ArtMix.
    
    Attributs :
    - email : Email unique (utilisé pour la connexion)
    - nom : Nom complet de l'utilisateur
    - role : Type d'utilisateur (utilisateur, artiste, administrateur)
    - preferences : Préférences artistiques (JSON)
    - bio : Biographie de l'utilisateur
    - photo : Photo de profil
    - date_inscription : Date de création du compte
    """
    
    ROLE_CHOICES = [
        ('utilisateur', 'Utilisateur'),
        ('artiste', 'Artiste'),
        ('administrateur', 'Administrateur'),
    ]
    
    email = models.EmailField(unique=True, verbose_name="Email")
    nom = models.CharField(max_length=150, verbose_name="Nom complet")
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='utilisateur',
        verbose_name="Rôle"
    )
    preferences = models.JSONField(
        default=dict,
        blank=True,
        verbose_name="Préférences artistiques",
        help_text="Styles préférés : abstract, surreal, geometric, etc."
    )
    bio = models.TextField(blank=True, verbose_name="Biographie")
    photo = models.ImageField(
        upload_to='profiles/',
        blank=True,
        null=True,
        verbose_name="Photo de profil"
    )
    date_inscription = models.DateTimeField(
        default=timezone.now,
        verbose_name="Date d'inscription"
    )
    
    # Champs requis par Django pour l'authentification
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    
    objects = UserManager()
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['nom']
    
    class Meta:
        verbose_name = "Utilisateur"
        verbose_name_plural = "Utilisateurs"
        ordering = ['-date_inscription']
    
    def __str__(self):
        return f"{self.nom} ({self.email})"
    
    def get_preferences_list(self):
        """Retourne la liste des styles préférés"""
        return self.preferences.get('styles', [])
    
    def add_preference(self, style):
        """Ajoute un style aux préférences"""
        if 'styles' not in self.preferences:
            self.preferences['styles'] = []
        if style not in self.preferences['styles']:
            self.preferences['styles'].append(style)
            self.save()
    
    def artworks_count(self):
        """Retourne le nombre d'œuvres créées par l'utilisateur"""
        return self.artworks.count()


# ==================== MODÈLE ŒUVRE D'ART ====================
class Artwork(models.Model):
    """
    Modèle représentant une œuvre d'art générée.
    
    Attributs :
    - titre : Titre de l'œuvre
    - image : Fichier image de l'œuvre
    - description : Description de l'œuvre
    - style : Style artistique (abstract, surreal, geometric, etc.)
    - createur : Utilisateur ayant créé l'œuvre
    - date_creation : Date de génération de l'œuvre
    - parametres_generation : Paramètres utilisés pour générer l'œuvre (JSON)
    """
    
    STYLE_CHOICES = [
        ('abstract', 'Abstrait'),
        ('surreal', 'Surréaliste'),
        ('geometric', 'Géométrique'),
        ('impressionist', 'Impressionniste'),
        ('minimalist', 'Minimaliste'),
        ('cyberpunk', 'Cyberpunk'),
        ('nature', 'Nature'),
        ('cosmic', 'Cosmique'),
    ]
    
    titre = models.CharField(max_length=200, verbose_name="Titre")
    image = models.ImageField(
        upload_to='artworks/',
        verbose_name="Image de l'œuvre"
    )
    description = models.TextField(blank=True, verbose_name="Description")
    style = models.CharField(
        max_length=50,
        choices=STYLE_CHOICES,
        verbose_name="Style artistique"
    )
    createur = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='artworks',
        verbose_name="Créateur"
    )
    date_creation = models.DateTimeField(
        default=timezone.now,
        verbose_name="Date de création"
    )
    parametres_generation = models.JSONField(
        default=dict,
        verbose_name="Paramètres de génération",
        help_text="Couleur, émotion, complexité, etc."
    )
    
    class Meta:
        verbose_name = "Œuvre d'art"
        verbose_name_plural = "Œuvres d'art"
        ordering = ['-date_creation']
    
    def __str__(self):
        return f"{self.titre} - {self.createur.nom}"
    
    def get_style_display_fr(self):
        """Retourne le nom du style en français"""
        return dict(self.STYLE_CHOICES).get(self.style, self.style)
    
    def customizations_count(self):
        """Retourne le nombre de personnalisations de cette œuvre"""
        return self.customizations.count()


# ==================== MODÈLE PERSONNALISATION ====================
class Customization(models.Model):
    """
    Modèle représentant une personnalisation d'œuvre par un utilisateur.
    
    Attributs :
    - oeuvre : Œuvre d'origine
    - utilisateur : Utilisateur ayant personnalisé l'œuvre
    - parametres : Paramètres de personnalisation (JSON)
    - rendu_final : Image finale après personnalisation
    - date_modification : Date de la personnalisation
    """
    
    oeuvre = models.ForeignKey(
        Artwork,
        on_delete=models.CASCADE,
        related_name='customizations',
        verbose_name="Œuvre originale"
    )
    utilisateur = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='customizations',
        verbose_name="Utilisateur"
    )
    parametres = models.JSONField(
        default=dict,
        verbose_name="Paramètres de personnalisation",
        help_text="Couleur, luminosité, contraste, filtre, etc."
    )
    rendu_final = models.ImageField(
        upload_to='customizations/',
        blank=True,
        null=True,
        verbose_name="Rendu final personnalisé"
    )
    date_modification = models.DateTimeField(
        default=timezone.now,
        verbose_name="Date de modification"
    )
    
    class Meta:
        verbose_name = "Personnalisation"
        verbose_name_plural = "Personnalisations"
        ordering = ['-date_modification']
        unique_together = ['oeuvre', 'utilisateur', 'date_modification']
    
    def __str__(self):
        return f"Personnalisation de '{self.oeuvre.titre}' par {self.utilisateur.nom}"
    
    def get_parametres_display(self):
        """Retourne une représentation lisible des paramètres"""
        return json.dumps(self.parametres, indent=2, ensure_ascii=False)


# ==================== MODÈLE RÉCLAMATION ====================
class Complaint(models.Model):
    """
    Modèle représentant une réclamation utilisateur.
    
    Attributs :
    - utilisateur : Utilisateur ayant soumis la réclamation
    - sujet : Sujet de la réclamation
    - description : Description détaillée du problème
    - statut : État de traitement (en attente, en cours, traité)
    - categorie_ia : Catégorie attribuée automatiquement par l'IA
    - date : Date de soumission
    """
    
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('en_cours', 'En cours de traitement'),
        ('traite', 'Traité'),
        ('rejete', 'Rejeté'),
    ]
    
    CATEGORIE_CHOICES = [
        ('bug', 'Bug technique'),
        ('abus', 'Abus de contenu'),
        ('amelioration', 'Demande d\'amélioration'),
        ('autre', 'Autre'),
    ]
    
    utilisateur = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='complaints',
        verbose_name="Utilisateur"
    )
    sujet = models.CharField(max_length=200, verbose_name="Sujet")
    description = models.TextField(verbose_name="Description détaillée")
    statut = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default='en_attente',
        verbose_name="Statut"
    )
    categorie_ia = models.CharField(
        max_length=20,
        choices=CATEGORIE_CHOICES,
        default='autre',
        verbose_name="Catégorie (IA)",
        help_text="Catégorie attribuée automatiquement par l'IA"
    )
    date = models.DateTimeField(
        default=timezone.now,
        verbose_name="Date de soumission"
    )
    reponse_admin = models.TextField(
        blank=True,
        verbose_name="Réponse de l'administrateur"
    )
    
    class Meta:
        verbose_name = "Réclamation"
        verbose_name_plural = "Réclamations"
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.sujet} - {self.utilisateur.nom} ({self.get_statut_display()})"
    
    def mark_as_processed(self, admin_response=""):
        """Marque la réclamation comme traitée"""
        self.statut = 'traite'
        if admin_response:
            self.reponse_admin = admin_response
        self.save()

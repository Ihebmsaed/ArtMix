"""
Configuration de l'interface d'administration Django pour ArtMix.
Permet de gérer les utilisateurs, œuvres, personnalisations et réclamations.
"""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Artwork, Customization, Complaint


# ==================== ADMINISTRATION DES UTILISATEURS ====================
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Configuration de l'interface admin pour les utilisateurs"""
    
    list_display = ('email', 'nom', 'role', 'date_inscription', 'is_active')
    list_filter = ('role', 'is_active', 'date_inscription')
    search_fields = ('email', 'nom')
    ordering = ('-date_inscription',)
    
    fieldsets = (
        ('Informations de connexion', {
            'fields': ('email', 'password')
        }),
        ('Informations personnelles', {
            'fields': ('nom', 'bio', 'photo', 'role')
        }),
        ('Préférences artistiques', {
            'fields': ('preferences',)
        }),
        ('Permissions', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),
        ('Dates importantes', {
            'fields': ('date_inscription', 'last_login')
        }),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'nom', 'password1', 'password2', 'role'),
        }),
    )
    
    readonly_fields = ('date_inscription', 'last_login')


# ==================== ADMINISTRATION DES ŒUVRES ====================
@admin.register(Artwork)
class ArtworkAdmin(admin.ModelAdmin):
    """Configuration de l'interface admin pour les œuvres d'art"""
    
    list_display = ('titre', 'style', 'createur', 'date_creation', 'customizations_count')
    list_filter = ('style', 'date_creation')
    search_fields = ('titre', 'description', 'createur__nom')
    date_hierarchy = 'date_creation'
    readonly_fields = ('date_creation',)
    
    fieldsets = (
        ('Informations de l\'œuvre', {
            'fields': ('titre', 'description', 'style')
        }),
        ('Média', {
            'fields': ('image',)
        }),
        ('Création', {
            'fields': ('createur', 'date_creation')
        }),
        ('Paramètres de génération', {
            'fields': ('parametres_generation',),
            'classes': ('collapse',)
        }),
    )


# ==================== ADMINISTRATION DES PERSONNALISATIONS ====================
@admin.register(Customization)
class CustomizationAdmin(admin.ModelAdmin):
    """Configuration de l'interface admin pour les personnalisations"""
    
    list_display = ('oeuvre', 'utilisateur', 'date_modification')
    list_filter = ('date_modification',)
    search_fields = ('oeuvre__titre', 'utilisateur__nom')
    date_hierarchy = 'date_modification'
    readonly_fields = ('date_modification',)
    
    fieldsets = (
        ('Relation', {
            'fields': ('oeuvre', 'utilisateur')
        }),
        ('Personnalisation', {
            'fields': ('parametres', 'rendu_final')
        }),
        ('Date', {
            'fields': ('date_modification',)
        }),
    )


# ==================== ADMINISTRATION DES RÉCLAMATIONS ====================
@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    """Configuration de l'interface admin pour les réclamations"""
    
    list_display = ('sujet', 'utilisateur', 'categorie_ia', 'statut', 'date')
    list_filter = ('statut', 'categorie_ia', 'date')
    search_fields = ('sujet', 'description', 'utilisateur__nom')
    date_hierarchy = 'date'
    readonly_fields = ('date',)
    
    fieldsets = (
        ('Informations de la réclamation', {
            'fields': ('utilisateur', 'sujet', 'description')
        }),
        ('Classification', {
            'fields': ('categorie_ia', 'statut')
        }),
        ('Réponse administrative', {
            'fields': ('reponse_admin',)
        }),
        ('Date', {
            'fields': ('date',)
        }),
    )
    
    actions = ['mark_as_processed']
    
    def mark_as_processed(self, request, queryset):
        """Action pour marquer plusieurs réclamations comme traitées"""
        updated = queryset.update(statut='traite')
        self.message_user(request, f'{updated} réclamation(s) marquée(s) comme traitée(s).')
    mark_as_processed.short_description = "Marquer comme traité"


# Configuration du site d'administration
admin.site.site_header = "Administration ArtMix"
admin.site.site_title = "ArtMix Admin"
admin.site.index_title = "Gestion de la plateforme ArtMix"

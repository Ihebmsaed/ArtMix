"""
Serializers pour l'API REST d'ArtMix.
Convertit les modèles Django en JSON pour l'interface React.
"""

from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User, Artwork, Customization, Complaint


class UserSerializer(serializers.ModelSerializer):
    """Serializer pour le modèle User"""
    
    password = serializers.CharField(write_only=True, required=False)
    artwork_count = serializers.SerializerMethodField()
    customization_count = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = [
            'id', 'email', 'nom', 'role', 'bio', 'photo',
            'preferences', 'is_active', 'date_inscription', 'last_login',
            'artwork_count', 'customization_count', 'password'
        ]
        read_only_fields = ['id', 'date_inscription', 'last_login']
    
    def get_artwork_count(self, obj):
        """Retourne le nombre d'œuvres créées par l'utilisateur"""
        return obj.artworks.count()
    
    def get_customization_count(self, obj):
        """Retourne le nombre de personnalisations créées"""
        return obj.customizations.count()
    
    def create(self, validated_data):
        """Création d'un utilisateur avec hachage du mot de passe"""
        password = validated_data.pop('password', None)
        user = User(**validated_data)
        if password:
            user.set_password(password)
        user.save()
        return user
    
    def update(self, instance, validated_data):
        """Mise à jour avec gestion du mot de passe"""
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance


class UserRegisterSerializer(serializers.ModelSerializer):
    """Serializer pour l'inscription d'un nouvel utilisateur"""
    
    password = serializers.CharField(write_only=True, min_length=6)
    password_confirm = serializers.CharField(write_only=True, min_length=6)
    first_name = serializers.CharField(write_only=True, required=False)
    last_name = serializers.CharField(write_only=True, required=False)
    username = serializers.CharField(write_only=True, required=False)
    nom = serializers.CharField(required=False)  # Rendu optionnel car construit depuis first_name/last_name
    
    class Meta:
        model = User
        fields = ['email', 'nom', 'password', 'password_confirm', 'role', 'bio', 'first_name', 'last_name', 'username']
    
    def validate(self, data):
        """Validation des mots de passe et construction du nom"""
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError({
                'password': 'Les mots de passe ne correspondent pas.'
            })
        
        # Construire le nom complet à partir de first_name et last_name si fournis
        if 'first_name' in data and 'last_name' in data:
            data['nom'] = f"{data['first_name']} {data['last_name']}"
        elif 'username' in data and 'nom' not in data:
            data['nom'] = data['username']
            
        return data
    
    def create(self, validated_data):
        """Création de l'utilisateur"""
        validated_data.pop('password_confirm')
        validated_data.pop('first_name', None)
        validated_data.pop('last_name', None)
        validated_data.pop('username', None)
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user


class UserLoginSerializer(serializers.Serializer):
    """Serializer pour la connexion"""
    
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    
    def validate(self, data):
        """Authentification de l'utilisateur"""
        email = data.get('email')
        password = data.get('password')
        
        if email and password:
            user = authenticate(username=email, password=password)
            if not user:
                raise serializers.ValidationError(
                    'Email ou mot de passe incorrect.'
                )
            if not user.is_active:
                raise serializers.ValidationError(
                    'Ce compte est désactivé.'
                )
            data['user'] = user
        else:
            raise serializers.ValidationError(
                'Email et mot de passe requis.'
            )
        
        return data


class ArtworkSerializer(serializers.ModelSerializer):
    """Serializer pour le modèle Artwork"""
    
    creator_name = serializers.CharField(source='createur.nom', read_only=True)
    creator_email = serializers.CharField(source='createur.email', read_only=True)
    customization_count = serializers.SerializerMethodField()
    
    # Alias pour compatibilité frontend
    title = serializers.CharField(source='titre')
    creator = serializers.PrimaryKeyRelatedField(source='createur', queryset=User.objects.all())
    created_at = serializers.DateTimeField(source='date_creation', read_only=True)
    generation_parameters = serializers.JSONField(source='parametres_generation', required=False)
    
    class Meta:
        model = Artwork
        fields = [
            'id', 'title', 'titre', 'description', 'image', 'style', 
            'creator', 'createur', 'creator_name', 'creator_email', 
            'generation_parameters', 'parametres_generation',
            'created_at', 'date_creation', 'customization_count'
        ]
        read_only_fields = ['id', 'created_at', 'date_creation']
    
    def get_customization_count(self, obj):
        """Retourne le nombre de personnalisations de cette œuvre"""
        return obj.customizations.count()


class ArtworkCreateSerializer(serializers.ModelSerializer):
    """Serializer pour la création d'œuvres (avec génération IA)"""
    
    style = serializers.ChoiceField(choices=Artwork.STYLE_CHOICES)
    color_palette = serializers.CharField(required=False, allow_blank=True)
    mood = serializers.CharField(required=False, allow_blank=True)
    complexity = serializers.IntegerField(min_value=1, max_value=10, default=5)
    
    # Alias pour compatibilité frontend
    title = serializers.CharField(source='titre', required=False)
    
    class Meta:
        model = Artwork
        fields = ['title', 'description', 'style', 'color_palette', 'mood', 'complexity']
    
    def create(self, validated_data):
        """Création avec génération automatique de l'image via IA"""
        from .ai_engine import generate_art
        from django.core.files.base import ContentFile
        import io
        
        # Extraction des paramètres de génération
        style = validated_data.get('style')
        titre = validated_data.get('titre', f'Œuvre {style}')
        description = validated_data.get('description', '')
        color_palette = validated_data.pop('color_palette', '#FF5733,#33FF57,#3357FF')
        mood = validated_data.pop('mood', 'energique')
        complexity = validated_data.pop('complexity', 5)
        createur = validated_data.get('createur')  # Fourni par perform_create
        
        # Génération de l'image via IA
        image_bytes = generate_art(
            style=style,
            color_palette=color_palette,
            mood=mood,
            complexity=complexity
        )
        
        # Création de l'œuvre
        artwork = Artwork(
            titre=titre,
            description=description,
            style=style,
            createur=createur,
            parametres_generation={
                'style': style,
                'color_palette': color_palette,
                'mood': mood,
                'complexity': complexity
            }
        )
        
        # Sauvegarde de l'image
        image_file = ContentFile(image_bytes)
        artwork.image.save(
            f'artwork_{style}_{createur.id}.png',
            image_file,
            save=False
        )
        artwork.save()
        
        return artwork


class CustomizationSerializer(serializers.ModelSerializer):
    """Serializer pour le modèle Customization"""
    
    user_name = serializers.CharField(source='utilisateur.nom', read_only=True)
    artwork_title = serializers.CharField(source='artwork.titre', read_only=True)
    original_image = serializers.ImageField(source='artwork.image', read_only=True)
    
    class Meta:
        model = Customization
        fields = [
            'id', 'artwork', 'utilisateur', 'user', 'user_name', 'artwork_title',
            'parametres_personnalisation', 'customization_parameters', 'image_rendue', 'rendered_image', 'original_image',
            'date_creation', 'created_at'
        ]
        read_only_fields = ['id', 'date_creation', 'created_at', 'rendered_image', 'image_rendue']


class CustomizationCreateSerializer(serializers.ModelSerializer):
    """Serializer pour créer une personnalisation avec génération"""
    
    artwork = serializers.PrimaryKeyRelatedField(queryset=Artwork.objects.all())
    variation_type = serializers.ChoiceField(
        choices=['rotate', 'color_shift', 'blur', 'enhance'],
        required=False,
        default='color_shift'
    )
    intensity = serializers.FloatField(min_value=0, max_value=1, default=0.5)
    
    class Meta:
        model = Customization
        fields = ['artwork', 'variation_type', 'intensity']
    
    def create(self, validated_data):
        """Création avec génération de variation"""
        from .ai_engine import generate_variations
        from django.core.files.base import ContentFile
        
        artwork = validated_data['artwork']
        variation_type = validated_data.pop('variation_type', 'color_shift')
        intensity = validated_data.pop('intensity', 0.5)
        
        # Génération de la variation
        variations = generate_variations(artwork.image.path, count=1)
        
        # Création de la personnalisation
        customization = Customization(
            artwork=artwork,
            user=self.context['request'].user,
            customization_parameters={
                'variation_type': variation_type,
                'intensity': intensity
            }
        )
        
        # Sauvegarde de l'image rendue
        if variations:
            image_file = ContentFile(variations[0])
            customization.rendered_image.save(
                f'custom_{artwork.id}_{customization.user.id}.png',
                image_file,
                save=False
            )
        
        customization.save()
        return customization


class ComplaintSerializer(serializers.ModelSerializer):
    """Serializer pour le modèle Complaint"""
    
    user_name = serializers.CharField(source='user.nom', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    
    class Meta:
        model = Complaint
        fields = [
            'id', 'user', 'user_name', 'user_email', 'category',
            'subject', 'description', 'status', 'admin_response',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'category', 'status', 'admin_response', 'created_at', 'updated_at']
    
    def create(self, validated_data):
        """Création avec catégorisation automatique via IA"""
        from .ai_engine import categorize_complaint
        
        complaint = Complaint(**validated_data)
        
        # Catégorisation automatique
        complaint.category = categorize_complaint(complaint.description)
        complaint.save()
        
        return complaint


class ComplaintAdminSerializer(serializers.ModelSerializer):
    """Serializer pour l'administration des réclamations"""
    
    class Meta:
        model = Complaint
        fields = ['status', 'admin_response']
    
    def update(self, instance, validated_data):
        """Mise à jour du statut et de la réponse"""
        instance.status = validated_data.get('status', instance.status)
        instance.admin_response = validated_data.get('admin_response', instance.admin_response)
        instance.save()
        return instance


class StatsSerializer(serializers.Serializer):
    """Serializer pour les statistiques du dashboard"""
    
    total_users = serializers.IntegerField()
    total_artworks = serializers.IntegerField()
    total_customizations = serializers.IntegerField()
    total_complaints = serializers.IntegerField()
    pending_complaints = serializers.IntegerField()
    artworks_by_style = serializers.DictField()
    recent_users = UserSerializer(many=True)
    recent_artworks = ArtworkSerializer(many=True)

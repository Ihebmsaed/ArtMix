"""
API Views pour ArtMix - Backend REST pour React.
Fournit tous les endpoints nécessaires pour le frontend React.
"""

from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from django.db.models import Count, Q
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import User, Artwork, Customization, Complaint
from .serializers import (
    UserSerializer, UserRegisterSerializer, UserLoginSerializer,
    ArtworkSerializer, ArtworkCreateSerializer,
    CustomizationSerializer, CustomizationCreateSerializer,
    ComplaintSerializer, ComplaintAdminSerializer,
    StatsSerializer
)


# ====================================
# AUTHENTIFICATION
# ====================================

@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    """
    Inscription d'un nouvel utilisateur.
    POST /api/auth/register/
    """
    serializer = UserRegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        
        # Génération des tokens JWT
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'user': UserSerializer(user).data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            },
            'message': 'Inscription réussie ! Bienvenue sur ArtMix.'
        }, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):
    """
    Connexion utilisateur avec JWT.
    POST /api/auth/login/
    """
    serializer = UserLoginSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.validated_data['user']
        
        # Génération des tokens JWT
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'user': UserSerializer(user).data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            },
            'message': f'Bienvenue {user.nom} !'
        }, status=status.HTTP_200_OK)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_user(request):
    """
    Déconnexion utilisateur.
    POST /api/auth/logout/
    """
    try:
        refresh_token = request.data.get('refresh_token')
        token = RefreshToken(refresh_token)
        token.blacklist()
        return Response({
            'message': 'Déconnexion réussie.'
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': 'Token invalide.'
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def current_user(request):
    """
    Récupère les informations de l'utilisateur connecté.
    GET /api/auth/me/
    """
    serializer = UserSerializer(request.user)
    return Response(serializer.data)


# ====================================
# USERS
# ====================================

class UserViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des utilisateurs.
    
    Endpoints:
    - GET /api/users/ - Liste des utilisateurs
    - GET /api/users/{id}/ - Détails d'un utilisateur
    - PUT /api/users/{id}/ - Modifier un utilisateur
    - DELETE /api/users/{id}/ - Supprimer un utilisateur
    """
    
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['full_name', 'email']
    filterset_fields = ['role', 'is_active']
    ordering_fields = ['date_joined', 'full_name']
    ordering = ['-date_joined']
    
    def get_permissions(self):
        """Les admins peuvent tout faire, les users peuvent se voir"""
        if self.action in ['list', 'destroy']:
            return [IsAdminUser()]
        return [IsAuthenticated()]
    
    @action(detail=True, methods=['get'])
    def artworks(self, request, pk=None):
        """
        Récupère les œuvres d'un utilisateur.
        GET /api/users/{id}/artworks/
        """
        user = self.get_object()
        artworks = user.artworks.all()
        serializer = ArtworkSerializer(artworks, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def customizations(self, request, pk=None):
        """
        Récupère les personnalisations d'un utilisateur.
        GET /api/users/{id}/customizations/
        """
        user = self.get_object()
        customizations = user.customizations.all()
        serializer = CustomizationSerializer(customizations, many=True)
        return Response(serializer.data)


# ====================================
# ARTWORKS
# ====================================

class ArtworkViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour la gestion des œuvres d'art.
    
    Endpoints:
    - GET /api/artworks/ - Liste/Galerie des œuvres
    - POST /api/artworks/ - Créer une œuvre (avec génération IA)
    - GET /api/artworks/{id}/ - Détails d'une œuvre
    - PUT /api/artworks/{id}/ - Modifier une œuvre
    - DELETE /api/artworks/{id}/ - Supprimer une œuvre
    """
    
    queryset = Artwork.objects.select_related('createur').all()
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['style', 'createur']
    search_fields = ['titre', 'description']
    ordering_fields = ['date_creation', 'titre']
    ordering = ['-date_creation']
    
    def get_serializer_class(self):
        """Utilise des serializers différents selon l'action"""
        if self.action == 'create':
            return ArtworkCreateSerializer
        return ArtworkSerializer
    
    def get_queryset(self):
        """Retourne toutes les œuvres"""
        return super().get_queryset()
    
    def perform_create(self, serializer):
        """Assigne le créateur lors de la création"""
        serializer.save(createur=self.request.user)
    
    @action(detail=False, methods=['get'])
    def styles(self, request):
        """
        Récupère les statistiques par style.
        GET /api/artworks/styles/
        """
        styles = Artwork.objects.values('style').annotate(
            count=Count('id')
        ).order_by('-count')
        
        return Response({
            'styles': list(styles),
            'available_styles': [
                {'value': choice[0], 'label': choice[1]}
                for choice in Artwork.STYLE_CHOICES
            ]
        })
    
    @action(detail=True, methods=['get'])
    def customizations(self, request, pk=None):
        """
        Récupère les personnalisations d'une œuvre.
        GET /api/artworks/{id}/customizations/
        """
        artwork = self.get_object()
        customizations = artwork.customizations.all()
        serializer = CustomizationSerializer(customizations, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def my_artworks(self, request):
        """
        Récupère les œuvres de l'utilisateur connecté.
        GET /api/artworks/my_artworks/
        """
        artworks = self.get_queryset().filter(createur=request.user)
        serializer = self.get_serializer(artworks, many=True)
        return Response(serializer.data)


# ====================================
# CUSTOMIZATIONS
# ====================================

class CustomizationViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour les personnalisations d'œuvres.
    
    Endpoints:
    - GET /api/customizations/ - Liste des personnalisations
    - POST /api/customizations/ - Créer une personnalisation
    - GET /api/customizations/{id}/ - Détails
    - DELETE /api/customizations/{id}/ - Supprimer
    """
    
    queryset = Customization.objects.select_related('user', 'artwork').all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['artwork', 'user']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        """Utilise des serializers différents selon l'action"""
        if self.action == 'create':
            return CustomizationCreateSerializer
        return CustomizationSerializer
    
    def get_queryset(self):
        """Les users voient seulement leurs personnalisations"""
        queryset = super().get_queryset()
        
        if self.request.user.role == 'admin':
            return queryset
        
        return queryset.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        """Assigne l'utilisateur lors de la création"""
        serializer.save(user=self.request.user)


# ====================================
# COMPLAINTS
# ====================================

class ComplaintViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour les réclamations.
    
    Endpoints:
    - GET /api/complaints/ - Liste des réclamations
    - POST /api/complaints/ - Créer une réclamation
    - GET /api/complaints/{id}/ - Détails
    - PUT /api/complaints/{id}/ - Modifier (admin seulement)
    """
    
    queryset = Complaint.objects.select_related('user').all()
    serializer_class = ComplaintSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['status', 'category']
    ordering = ['-created_at']
    
    def get_queryset(self):
        """Les users voient leurs réclamations, les admins voient tout"""
        queryset = super().get_queryset()
        
        if self.request.user.role == 'admin':
            return queryset
        
        return queryset.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        """Assigne l'utilisateur lors de la création"""
        serializer.save(user=self.request.user)
    
    @action(detail=True, methods=['put'], permission_classes=[IsAdminUser])
    def respond(self, request, pk=None):
        """
        Permet à un admin de répondre à une réclamation.
        PUT /api/complaints/{id}/respond/
        """
        complaint = self.get_object()
        serializer = ComplaintAdminSerializer(complaint, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Réclamation mise à jour avec succès.',
                'complaint': ComplaintSerializer(complaint).data
            })
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ====================================
# DASHBOARD ADMIN
# ====================================

@api_view(['GET'])
@permission_classes([IsAdminUser])
def admin_dashboard(request):
    """
    Récupère les statistiques du dashboard admin.
    GET /api/admin/dashboard/
    """
    # Statistiques générales
    stats = {
        'total_users': User.objects.count(),
        'total_artworks': Artwork.objects.count(),
        'total_customizations': Customization.objects.count(),
        'total_complaints': Complaint.objects.count(),
        'pending_complaints': Complaint.objects.filter(status='pending').count(),
        
        # Œuvres par style
        'artworks_by_style': dict(
            Artwork.objects.values_list('style').annotate(count=Count('id'))
        ),
        
        # Utilisateurs récents
        'recent_users': UserSerializer(
            User.objects.order_by('-date_joined')[:5],
            many=True
        ).data,
        
        # Œuvres récentes
        'recent_artworks': ArtworkSerializer(
            Artwork.objects.select_related('creator').order_by('-created_at')[:10],
            many=True
        ).data,
    }
    
    serializer = StatsSerializer(stats)
    return Response(serializer.data)


# ====================================
# AI RECOMMENDATIONS
# ====================================

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_recommendations(request):
    """
    Récupère des recommandations personnalisées pour l'utilisateur.
    GET /api/ai/recommendations/
    """
    from .ai_engine import suggest_styles_for_user
    
    suggestions = suggest_styles_for_user(request.user)
    
    return Response({
        'recommendations': suggestions,
        'message': 'Recommandations basées sur votre historique et préférences.'
    })


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def analyze_artwork_emotion(request):
    """
    Analyse l'émotion d'une œuvre.
    POST /api/ai/analyze-emotion/
    Body: { "artwork_id": 123 }
    """
    from .ai_engine import analyze_emotion
    
    artwork_id = request.data.get('artwork_id')
    
    try:
        artwork = Artwork.objects.get(id=artwork_id)
        emotion_data = analyze_emotion(artwork.image.path)
        
        return Response({
            'artwork_id': artwork_id,
            'emotion': emotion_data,
            'message': 'Analyse émotionnelle effectuée.'
        })
    except Artwork.DoesNotExist:
        return Response({
            'error': 'Œuvre introuvable.'
        }, status=status.HTTP_404_NOT_FOUND)

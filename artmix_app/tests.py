"""
Tests unitaires pour l'application ArtMix
Exécuter avec : python manage.py test
"""

from django.test import TestCase, Client
from django.urls import reverse
from artmix_app.models import User, Artwork, Customization, Complaint
from artmix_app.ai_engine import (
    generate_art, suggest_styles_for_user, categorize_complaint
)


class UserModelTest(TestCase):
    """Tests pour le modèle User"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            email='test@example.com',
            nom='Test User',
            password='testpass123'
        )
    
    def test_user_creation(self):
        """Teste la création d'un utilisateur"""
        self.assertEqual(self.user.email, 'test@example.com')
        self.assertEqual(self.user.nom, 'Test User')
        self.assertEqual(self.user.role, 'utilisateur')
    
    def test_user_preferences(self):
        """Teste les préférences utilisateur"""
        self.user.add_preference('abstract')
        self.assertIn('abstract', self.user.get_preferences_list())
    
    def test_user_string_representation(self):
        """Teste la représentation en chaîne"""
        self.assertEqual(str(self.user), 'Test User (test@example.com)')


class ArtworkModelTest(TestCase):
    """Tests pour le modèle Artwork"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            email='artist@example.com',
            nom='Artist',
            password='pass123'
        )
    
    def test_artwork_count(self):
        """Teste le comptage d'œuvres d'un utilisateur"""
        initial_count = self.user.artworks_count()
        
        # Création d'une œuvre (sans image pour le test)
        artwork = Artwork.objects.create(
            titre='Test Artwork',
            style='abstract',
            createur=self.user,
            parametres_generation={'style': 'abstract'}
        )
        
        self.assertEqual(self.user.artworks_count(), initial_count + 1)


class AIEngineTest(TestCase):
    """Tests pour le moteur IA"""
    
    def test_generate_art(self):
        """Teste la génération d'art"""
        image = generate_art(
            style='abstract',
            color='blue',
            mood='calm',
            complexity=5
        )
        
        self.assertIsNotNone(image)
        self.assertEqual(image.size, (800, 800))
    
    def test_categorize_complaint_bug(self):
        """Teste la catégorisation de réclamation (bug)"""
        text = "L'application plante avec une erreur 500"
        category = categorize_complaint(text)
        
        self.assertEqual(category, 'bug')
    
    def test_categorize_complaint_improvement(self):
        """Teste la catégorisation de réclamation (amélioration)"""
        text = "Il serait bien d'ajouter une fonctionnalité de partage"
        category = categorize_complaint(text)
        
        self.assertEqual(category, 'amelioration')
    
    def test_suggest_styles(self):
        """Teste les suggestions de styles"""
        user = User.objects.create_user(
            email='test@example.com',
            nom='Test',
            password='pass'
        )
        user.preferences = {'styles': ['abstract', 'geometric']}
        user.save()
        
        suggestions = suggest_styles_for_user(user)
        
        self.assertIsInstance(suggestions, list)
        self.assertGreater(len(suggestions), 0)
        self.assertIn('style', suggestions[0])
        self.assertIn('score', suggestions[0])


class ViewsTest(TestCase):
    """Tests pour les vues"""
    
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            email='test@example.com',
            nom='Test User',
            password='testpass123'
        )
    
    def test_index_view(self):
        """Teste la page d'accueil"""
        response = self.client.get(reverse('index'))
        
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'ArtMix')
    
    def test_login_view(self):
        """Teste la connexion"""
        response = self.client.post(reverse('login'), {
            'email': 'test@example.com',
            'password': 'testpass123'
        })
        
        # Redirection après connexion réussie
        self.assertEqual(response.status_code, 302)
    
    def test_profile_requires_login(self):
        """Teste que le profil nécessite une connexion"""
        response = self.client.get(reverse('profile'))
        
        # Redirection vers login
        self.assertEqual(response.status_code, 302)
    
    def test_profile_with_login(self):
        """Teste l'accès au profil connecté"""
        self.client.login(email='test@example.com', password='testpass123')
        response = self.client.get(reverse('profile'))
        
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test User')


class ComplaintModelTest(TestCase):
    """Tests pour le modèle Complaint"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            email='user@example.com',
            nom='User',
            password='pass'
        )
    
    def test_complaint_creation(self):
        """Teste la création d'une réclamation"""
        complaint = Complaint.objects.create(
            utilisateur=self.user,
            sujet='Test complaint',
            description='This is a test',
            categorie_ia='bug'
        )
        
        self.assertEqual(complaint.statut, 'en_attente')
        self.assertEqual(complaint.categorie_ia, 'bug')
    
    def test_mark_as_processed(self):
        """Teste le marquage comme traité"""
        complaint = Complaint.objects.create(
            utilisateur=self.user,
            sujet='Test',
            description='Test',
            categorie_ia='autre'
        )
        
        complaint.mark_as_processed('Problème résolu')
        
        self.assertEqual(complaint.statut, 'traite')
        self.assertEqual(complaint.reponse_admin, 'Problème résolu')


class CustomizationModelTest(TestCase):
    """Tests pour le modèle Customization"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            email='user@example.com',
            nom='User',
            password='pass'
        )
        self.artwork = Artwork.objects.create(
            titre='Test Art',
            style='abstract',
            createur=self.user
        )
    
    def test_customization_creation(self):
        """Teste la création d'une personnalisation"""
        custom = Customization.objects.create(
            oeuvre=self.artwork,
            utilisateur=self.user,
            parametres={'brightness': 1.2, 'contrast': 1.1}
        )
        
        self.assertEqual(custom.oeuvre, self.artwork)
        self.assertEqual(custom.utilisateur, self.user)
        self.assertIn('brightness', custom.parametres)


# Exécution des tests
if __name__ == '__main__':
    import django
    from django.conf import settings
    from django.test.utils import get_runner
    
    django.setup()
    TestRunner = get_runner(settings)
    test_runner = TestRunner()
    failures = test_runner.run_tests(['artmix_app'])

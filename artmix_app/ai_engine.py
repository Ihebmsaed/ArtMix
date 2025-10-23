"""
Module d'intelligence artificielle pour ArtMix.
Contient les fonctions de génération d'art, recommandation et classification.

IMPORTANT : Ce sont des PLACEHOLDERS qui simulent le comportement de l'IA.
À remplacer plus tard par de vrais modèles ML (Stable Diffusion, GPT, etc.)
"""

import random
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import io
from django.core.files.base import ContentFile
import json


# ==================== GÉNÉRATION D'ART ALGORITHMIQUE ====================
def generate_art(style, color_palette='#FF6B6B,#4ECDC4,#45B7D1', mood='neutral', complexity=5, width=800, height=800):
    """
    Génère une œuvre d'art algorithmique basée sur les paramètres.
    
    PLACEHOLDER : Cette fonction crée des motifs géométriques simples.
    À remplacer par un vrai modèle génératif (Stable Diffusion, DALL-E, etc.)
    
    Args:
        style (str): Style artistique (abstract, geometric, surreal, etc.)
        color_palette (str): Palette de couleurs séparées par des virgules (ex: '#FF0000,#00FF00,#0000FF')
        mood (str): Émotion à transmettre (calm, energetic, dark, etc.)
        complexity (int): Niveau de complexité (1-10)
        width (int): Largeur de l'image
        height (int): Hauteur de l'image
    
    Returns:
        bytes: Image PNG en bytes
    """
    
    # Création d'une image de base
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)
    
    # Conversion de la palette hex en RGB
    def hex_to_rgb(hex_color):
        """Convertit une couleur hex (#FF0000) en tuple RGB (255, 0, 0)"""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    
    # Parse la palette fournie
    if color_palette and ',' in color_palette:
        custom_colors = color_palette.split(',')
        palette = [hex_to_rgb(c.strip()) for c in custom_colors if c.strip()]
    else:
        # Palette par défaut selon le mood si aucune palette fournie
        color_palettes = {
            'calm': [(135, 206, 250), (173, 216, 230), (176, 224, 230), (175, 238, 238)],
            'calme': [(135, 206, 250), (173, 216, 230), (176, 224, 230), (175, 238, 238)],
            'energetic': [(255, 69, 0), (255, 140, 0), (255, 215, 0), (255, 0, 0)],
            'energique': [(255, 69, 0), (255, 140, 0), (255, 215, 0), (255, 0, 0)],
            'dark': [(25, 25, 25), (50, 50, 50), (75, 75, 75), (100, 100, 100)],
            'sombre': [(25, 25, 25), (50, 50, 50), (75, 75, 75), (100, 100, 100)],
            'nature': [(34, 139, 34), (107, 142, 35), (154, 205, 50), (124, 252, 0)],
            'cosmic': [(75, 0, 130), (138, 43, 226), (147, 112, 219), (148, 0, 211)],
            'cosmique': [(75, 0, 130), (138, 43, 226), (147, 112, 219), (148, 0, 211)],
            'joyeux': [(255, 215, 0), (255, 182, 193), (255, 218, 185), (135, 206, 250)],
            'mysterieux': [(75, 0, 130), (25, 25, 25), (147, 112, 219), (50, 50, 50)],
            'mystérieux': [(75, 0, 130), (25, 25, 25), (147, 112, 219), (50, 50, 50)],
            'neutral': [(100, 149, 237), (255, 182, 193), (255, 218, 185), (221, 160, 221)]
        }
        palette = color_palettes.get(mood, color_palettes['neutral'])
    
    # Génération selon le style
    if style == 'abstract':
        # Formes abstraites aléatoires
        for _ in range(complexity * 5):
            color_choice = random.choice(palette)
            x1, y1 = random.randint(0, width), random.randint(0, height)
            x2, y2 = random.randint(0, width), random.randint(0, height)
            draw.ellipse([x1, y1, x2, y2], fill=color_choice, outline=None)
    
    elif style == 'geometric':
        # Motifs géométriques
        for i in range(complexity * 3):
            color_choice = random.choice(palette)
            size = random.randint(50, 200)
            x = random.randint(0, width - size)
            y = random.randint(0, height - size)
            
            shape = random.choice(['rectangle', 'polygon', 'circle'])
            if shape == 'rectangle':
                draw.rectangle([x, y, x + size, y + size], fill=color_choice)
            elif shape == 'circle':
                draw.ellipse([x, y, x + size, y + size], fill=color_choice)
            else:
                points = [(x + random.randint(-50, 50), y + random.randint(-50, 50)) for _ in range(5)]
                draw.polygon(points, fill=color_choice)
    
    elif style == 'minimalist':
        # Minimalisme : peu d'éléments, beaucoup d'espace
        bg_color = random.choice(palette)
        img = Image.new('RGB', (width, height), color=bg_color)
        draw = ImageDraw.Draw(img)
        
        for _ in range(complexity):
            color_choice = random.choice(palette)
            size = random.randint(100, 300)
            x = random.randint(0, width - size)
            y = random.randint(0, height - size)
            draw.rectangle([x, y, x + size, y + size], fill=color_choice)
    
    else:
        # Style par défaut : motif circulaire
        for i in range(complexity * 4):
            color_choice = random.choice(palette)
            radius = random.randint(20, 100)
            x = random.randint(radius, width - radius)
            y = random.randint(radius, height - radius)
            draw.ellipse([x - radius, y - radius, x + radius, y + radius], fill=color_choice)
    
    # Application de filtres selon le mood
    if mood in ['calm', 'calme']:
        img = img.filter(ImageFilter.GaussianBlur(radius=2))
    elif mood in ['energetic', 'energique']:
        enhancer = ImageEnhance.Contrast(img)
        img = enhancer.enhance(1.5)
    elif mood in ['dark', 'sombre']:
        enhancer = ImageEnhance.Brightness(img)
        img = enhancer.enhance(0.7)
    
    # Conversion en bytes pour sauvegarde
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='PNG')
    img_byte_arr.seek(0)
    return img_byte_arr.getvalue()


def save_generated_art(image, filename):
    """
    Sauvegarde une image PIL en tant que fichier Django.
    
    Args:
        image (PIL.Image): Image à sauvegarder
        filename (str): Nom du fichier
    
    Returns:
        ContentFile: Fichier Django prêt à être attaché à un modèle
    """
    img_io = io.BytesIO()
    image.save(img_io, format='PNG', quality=95)
    img_io.seek(0)
    return ContentFile(img_io.read(), name=filename)


# ==================== RECOMMANDATION DE STYLES ====================
def suggest_styles_for_user(user):
    """
    Suggère des styles artistiques basés sur l'historique et les préférences de l'utilisateur.
    
    PLACEHOLDER : Cette fonction utilise des règles simples.
    À remplacer par un modèle de recommandation ML (collaborative filtering, etc.)
    
    Args:
        user (User): L'utilisateur pour lequel suggérer des styles
    
    Returns:
        list: Liste de dictionnaires avec style et score de pertinence
    """
    
    # Récupération des préférences de l'utilisateur
    user_preferences = user.get_preferences_list()
    
    # Récupération de l'historique des œuvres créées
    user_artworks = user.artworks.all()
    created_styles = [artwork.style for artwork in user_artworks]
    
    # Tous les styles disponibles
    all_styles = ['abstract', 'surreal', 'geometric', 'impressionist', 
                  'minimalist', 'cyberpunk', 'nature', 'cosmic']
    
    # Calcul des scores de recommandation
    recommendations = []
    for style in all_styles:
        score = 0
        
        # +3 points si c'est dans les préférences
        if style in user_preferences:
            score += 3
        
        # +2 points si déjà créé (continuation de style)
        if style in created_styles:
            score += 2
        
        # +1 point aléatoire pour la découverte
        score += random.randint(0, 1)
        
        recommendations.append({
            'style': style,
            'score': score,
            'raison': _get_recommendation_reason(style, user_preferences, created_styles)
        })
    
    # Tri par score décroissant
    recommendations.sort(key=lambda x: x['score'], reverse=True)
    
    return recommendations[:5]  # Top 5 recommandations


def _get_recommendation_reason(style, preferences, history):
    """Helper pour générer une raison de recommandation"""
    if style in preferences:
        return f"Correspond à vos préférences"
    elif style in history:
        return f"Vous avez déjà exploré ce style"
    else:
        return f"Nouveau style à découvrir"


# ==================== CLASSIFICATION DE RÉCLAMATIONS ====================
def categorize_complaint(text):
    """
    Catégorise automatiquement une réclamation basée sur son contenu.
    
    PLACEHOLDER : Cette fonction utilise des mots-clés simples.
    À remplacer par un modèle NLP (BERT, GPT, classification de texte)
    
    Args:
        text (str): Texte de la réclamation (sujet + description)
    
    Returns:
        str: Catégorie ('bug', 'abus', 'amelioration', 'autre')
    """
    
    text_lower = text.lower()
    
    # Mots-clés pour détecter les bugs techniques
    bug_keywords = ['erreur', 'bug', 'crash', 'ne fonctionne pas', 'problème technique',
                    'ne charge pas', 'lent', 'plantage', 'erreur 500', 'erreur 404']
    
    # Mots-clés pour détecter les abus
    abuse_keywords = ['inapproprié', 'offensant', 'harcèlement', 'spam', 'abus',
                      'contenu choquant', 'violation', 'signaler']
    
    # Mots-clés pour détecter les demandes d'amélioration
    improvement_keywords = ['suggestion', 'amélioration', 'fonctionnalité', 'ajouter',
                           'proposer', 'serait bien', 'pourrait', 'devrait']
    
    # Calcul des scores
    bug_score = sum(1 for keyword in bug_keywords if keyword in text_lower)
    abuse_score = sum(1 for keyword in abuse_keywords if keyword in text_lower)
    improvement_score = sum(1 for keyword in improvement_keywords if keyword in text_lower)
    
    # Détermination de la catégorie
    scores = {
        'bug': bug_score,
        'abus': abuse_score,
        'amelioration': improvement_score
    }
    
    max_category = max(scores, key=scores.get)
    
    # Si aucun mot-clé ne correspond, c'est "autre"
    if scores[max_category] == 0:
        return 'autre'
    
    return max_category


# ==================== GÉNÉRATION DE VARIANTES ====================
def generate_variations(base_image, count=3):
    """
    Génère des variations d'une image de base.
    
    PLACEHOLDER : Cette fonction applique des transformations simples.
    À remplacer par un modèle de variation d'images (VAE, StyleGAN, etc.)
    
    Args:
        base_image (PIL.Image): Image de base
        count (int): Nombre de variations à générer
    
    Returns:
        list: Liste d'images PIL variées
    """
    
    variations = []
    
    for i in range(count):
        img = base_image.copy()
        
        # Application de transformations aléatoires
        transformation = random.choice(['rotate', 'filter', 'color', 'mirror'])
        
        if transformation == 'rotate':
            angle = random.choice([90, 180, 270])
            img = img.rotate(angle)
        
        elif transformation == 'filter':
            filters = [ImageFilter.BLUR, ImageFilter.CONTOUR, 
                      ImageFilter.DETAIL, ImageFilter.EDGE_ENHANCE]
            img = img.filter(random.choice(filters))
        
        elif transformation == 'color':
            enhancer_type = random.choice([ImageEnhance.Color, ImageEnhance.Contrast, ImageEnhance.Brightness])
            enhancer = enhancer_type(img)
            img = enhancer.enhance(random.uniform(0.7, 1.3))
        
        elif transformation == 'mirror':
            img = img.transpose(Image.FLIP_LEFT_RIGHT)
        
        variations.append(img)
    
    return variations


# ==================== ANALYSE D'ÉMOTION DANS UNE IMAGE ====================
def analyze_emotion(image):
    """
    Analyse l'émotion transmise par une image.
    
    PLACEHOLDER : Cette fonction analyse les couleurs dominantes.
    À remplacer par un modèle de classification d'émotions visuelles.
    
    Args:
        image (PIL.Image): Image à analyser
    
    Returns:
        dict: Dictionnaire avec émotions et scores
    """
    
    # Récupération des couleurs dominantes (simplifiée)
    img_small = image.resize((100, 100))
    pixels = list(img_small.getdata())
    
    # Calcul de la luminosité moyenne
    avg_brightness = sum(sum(p[:3]) / 3 for p in pixels) / len(pixels)
    
    # Calcul de la saturation moyenne (approximation)
    avg_saturation = sum(max(p[:3]) - min(p[:3]) for p in pixels) / len(pixels)
    
    # Détermination des émotions selon luminosité et saturation
    emotions = {}
    
    if avg_brightness > 180:
        emotions['joyeux'] = 0.8
        emotions['calme'] = 0.6
    elif avg_brightness < 80:
        emotions['sombre'] = 0.8
        emotions['mystérieux'] = 0.7
    else:
        emotions['neutre'] = 0.7
    
    if avg_saturation > 100:
        emotions['énergique'] = 0.8
        emotions['vibrant'] = 0.7
    elif avg_saturation < 30:
        emotions['apaisant'] = 0.7
        emotions['minimaliste'] = 0.6
    
    return emotions

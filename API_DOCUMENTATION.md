# 🎨 ArtMix - API REST Documentation

## 🔗 URL de base
```
http://127.0.0.1:8000/api/
```

## 🔐 Authentification

### S'inscrire
```http
POST /api/auth/register/
Content-Type: application/json

{
  "email": "user@example.com",
  "full_name": "John Doe",
  "password": "password123",
  "password_confirm": "password123",
  "role": "user",
  "bio": "Je suis un artiste"
}
```

**Réponse (201 Created):**
```json
{
  "user": {
    "id": 1,
    "email": "user@example.com",
    "full_name": "John Doe",
    "role": "user",
    "bio": "Je suis un artiste",
    "profile_photo": null,
    "preferences": {},
    "is_active": true,
    "date_joined": "2025-10-23T13:00:00",
    "artwork_count": 0,
    "customization_count": 0
  },
  "tokens": {
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
  },
  "message": "Inscription réussie ! Bienvenue sur ArtMix."
}
```

### Se connecter
```http
POST /api/auth/login/
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123"
}
```

**Réponse (200 OK):**
```json
{
  "user": {...},
  "tokens": {
    "refresh": "...",
    "access": "..."
  },
  "message": "Bienvenue John Doe !"
}
```

### Rafraîchir le token
```http
POST /api/auth/token/refresh/
Content-Type: application/json

{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Utilisateur actuel
```http
GET /api/auth/me/
Authorization: Bearer {access_token}
```

---

## 🎨 Œuvres d'Art

### Lister les œuvres
```http
GET /api/artworks/
GET /api/artworks/?style=geometric
GET /api/artworks/?is_public=true
GET /api/artworks/?search=nature
GET /api/artworks/?ordering=-created_at
```

**Réponse:**
```json
{
  "count": 19,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Œuvre Geometric #1",
      "description": "Une belle œuvre géométrique",
      "image": "/media/artworks/seed_1_geometric_1761221931.png",
      "style": "geometric",
      "creator": 3,
      "creator_name": "Marie Martin",
      "creator_email": "marie.martin@example.com",
      "generation_parameters": {
        "style": "geometric",
        "color_palette": "#FF5733,#33FF57",
        "mood": "énergique",
        "complexity": 5
      },
      "is_public": true,
      "created_at": "2025-10-23T12:30:00",
      "updated_at": "2025-10-23T12:30:00",
      "customization_count": 2
    }
  ]
}
```

### Créer une œuvre (avec génération IA)
```http
POST /api/artworks/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "title": "Mon Chef-d'œuvre",
  "description": "Créé avec l'IA",
  "style": "geometric",
  "color_palette": "#FF5733,#33FF57,#3357FF",
  "mood": "énergique",
  "complexity": 7,
  "is_public": true
}
```

**Réponse (201 Created):**
```json
{
  "id": 20,
  "title": "Mon Chef-d'œuvre",
  "description": "Créé avec l'IA",
  "image": "/media/artworks/artwork_geometric_5.png",
  "style": "geometric",
  "creator": 5,
  "creator_name": "John Doe",
  "creator_email": "john@example.com",
  "generation_parameters": {
    "style": "geometric",
    "color_palette": "#FF5733,#33FF57,#3357FF",
    "mood": "énergique",
    "complexity": 7
  },
  "is_public": true,
  "created_at": "2025-10-23T14:00:00",
  "customization_count": 0
}
```

### Détails d'une œuvre
```http
GET /api/artworks/1/
```

### Mes œuvres
```http
GET /api/artworks/my_artworks/
Authorization: Bearer {access_token}
```

### Statistiques des styles
```http
GET /api/artworks/styles/
```

**Réponse:**
```json
{
  "styles": [
    {"style": "geometric", "count": 7},
    {"style": "abstract", "count": 3},
    {"style": "cyberpunk", "count": 2}
  ],
  "available_styles": [
    {"value": "geometric", "label": "Géométrique"},
    {"value": "abstract", "label": "Abstrait"},
    {"value": "impressionist", "label": "Impressionniste"},
    {"value": "surreal", "label": "Surréaliste"},
    {"value": "minimalist", "label": "Minimaliste"},
    {"value": "cyberpunk", "label": "Cyberpunk"},
    {"value": "nature", "label": "Nature"},
    {"value": "cosmic", "label": "Cosmique"}
  ]
}
```

### Personnalisations d'une œuvre
```http
GET /api/artworks/1/customizations/
```

---

## ✨ Personnalisations

### Créer une personnalisation
```http
POST /api/customizations/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "artwork": 1,
  "variation_type": "color_shift",
  "intensity": 0.7
}
```

**Types de variation disponibles:**
- `rotate` - Rotation de l'image
- `color_shift` - Changement de palette
- `blur` - Effet de flou
- `enhance` - Amélioration des couleurs

---

## 📢 Réclamations

### Créer une réclamation (catégorisation IA automatique)
```http
POST /api/complaints/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "subject": "Problème de chargement",
  "description": "Les images ne se chargent pas correctement. Bug à corriger."
}
```

**Réponse (201 Created):**
```json
{
  "id": 5,
  "user": 3,
  "user_name": "John Doe",
  "user_email": "john@example.com",
  "category": "bug",  // ← Catégorisé automatiquement par IA !
  "subject": "Problème de chargement",
  "description": "Les images ne se chargent pas correctement...",
  "status": "pending",
  "admin_response": null,
  "created_at": "2025-10-23T14:00:00",
  "updated_at": "2025-10-23T14:00:00"
}
```

### Lister mes réclamations
```http
GET /api/complaints/
Authorization: Bearer {access_token}
```

### Filtrer par statut
```http
GET /api/complaints/?status=pending
GET /api/complaints/?status=resolved
GET /api/complaints/?category=bug
```

### Répondre à une réclamation (Admin uniquement)
```http
PUT /api/complaints/5/respond/
Authorization: Bearer {admin_access_token}
Content-Type: application/json

{
  "status": "resolved",
  "admin_response": "Problème résolu dans la version 1.1"
}
```

---

## 👤 Utilisateurs

### Liste des utilisateurs (Admin)
```http
GET /api/users/
Authorization: Bearer {admin_access_token}
```

### Détails d'un utilisateur
```http
GET /api/users/3/
Authorization: Bearer {access_token}
```

### Modifier son profil
```http
PUT /api/users/3/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "full_name": "John Doe Updated",
  "bio": "Nouvelle bio",
  "preferences": {
    "favorite_style": "geometric",
    "theme": "dark"
  }
}
```

### Œuvres d'un utilisateur
```http
GET /api/users/3/artworks/
```

---

## 🤖 Intelligence Artificielle

### Recommandations personnalisées
```http
GET /api/ai/recommendations/
Authorization: Bearer {access_token}
```

**Réponse:**
```json
{
  "recommendations": [
    {
      "style": "geometric",
      "score": 0.85,
      "reason": "Basé sur votre historique"
    },
    {
      "style": "cyberpunk",
      "score": 0.72,
      "reason": "Popularité croissante"
    }
  ],
  "message": "Recommandations basées sur votre historique et préférences."
}
```

### Analyser l'émotion d'une œuvre
```http
POST /api/ai/analyze-emotion/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "artwork_id": 1
}
```

**Réponse:**
```json
{
  "artwork_id": 1,
  "emotion": {
    "dominant_color": "#FF5733",
    "mood": "énergique",
    "brightness": 0.65,
    "warmth": 0.78
  },
  "message": "Analyse émotionnelle effectuée."
}
```

---

## 📊 Dashboard Admin

### Statistiques complètes
```http
GET /api/admin/dashboard/
Authorization: Bearer {admin_access_token}
```

**Réponse:**
```json
{
  "total_users": 7,
  "total_artworks": 19,
  "total_customizations": 10,
  "total_complaints": 4,
  "pending_complaints": 2,
  "artworks_by_style": {
    "geometric": 7,
    "abstract": 3,
    "cosmic": 4,
    "cyberpunk": 2,
    "minimalist": 3
  },
  "recent_users": [
    {
      "id": 7,
      "email": "latest@example.com",
      "full_name": "Latest User",
      "date_joined": "2025-10-23T13:00:00"
    }
  ],
  "recent_artworks": [
    {
      "id": 19,
      "title": "Dernière œuvre",
      "creator_name": "Alice",
      "created_at": "2025-10-23T12:45:00"
    }
  ]
}
```

---

## 🔍 Filtres et Recherche

### Filtres disponibles

**Artworks:**
- `?style=geometric` - Filtrer par style
- `?is_public=true` - Œuvres publiques uniquement
- `?search=nature` - Recherche dans titre/description
- `?ordering=-created_at` - Tri (created_at, title, -created_at)
- `?creator=3` - Par créateur

**Pagination:**
- `?page=2` - Page 2
- `?page_size=50` - 50 éléments par page

---

## 🛠️ Exemples d'Utilisation

### JavaScript (Fetch API)

```javascript
// Login
const login = async (email, password) => {
  const response = await fetch('http://127.0.0.1:8000/api/auth/login/', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, password })
  });
  const data = await response.json();
  localStorage.setItem('access_token', data.tokens.access);
  return data.user;
};

// Créer une œuvre
const createArtwork = async (artworkData) => {
  const token = localStorage.getItem('access_token');
  const response = await fetch('http://127.0.0.1:8000/api/artworks/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`
    },
    body: JSON.stringify(artworkData)
  });
  return await response.json();
};

// Charger la galerie
const loadGallery = async (filters = {}) => {
  const params = new URLSearchParams(filters);
  const response = await fetch(`http://127.0.0.1:8000/api/artworks/?${params}`);
  return await response.json();
};
```

### React avec Axios

```javascript
import axios from 'axios';

const api = axios.create({
  baseURL: 'http://127.0.0.1:8000/api'
});

// Intercepteur pour JWT
api.interceptors.request.use(config => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Utilisation
const artworks = await api.get('/artworks/', {
  params: { style: 'geometric', is_public: true }
});
```

---

## ⚠️ Codes d'Erreur

- `200` - OK
- `201` - Created
- `400` - Bad Request (données invalides)
- `401` - Unauthorized (token invalide)
- `403` - Forbidden (permissions insuffisantes)
- `404` - Not Found
- `500` - Server Error

---

## 🧪 Test de l'API

Vous pouvez tester l'API avec :
1. **Postman** - https://www.postman.com/
2. **Thunder Client** (extension VS Code)
3. **curl** en ligne de commande
4. **httpie** - https://httpie.io/

**Exemple curl:**
```bash
# Login
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@artmix.com","password":"admin123"}'

# Créer une œuvre
curl -X POST http://127.0.0.1:8000/api/artworks/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{"title":"Test","style":"geometric","complexity":5}'
```

---

**L'API est prête à être utilisée ! 🚀**

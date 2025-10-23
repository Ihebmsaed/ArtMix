# 🧪 Mock Data - ArtMix React Frontend

## 📝 Données de Test pour l'Interface React

### 1️⃣ Comptes Utilisateurs Existants (Seed Data)

#### 🔑 Admin
```json
{
  "email": "admin@artmix.com",
  "password": "admin123"
}
```

#### 👨‍🎨 Artiste
```json
{
  "email": "jean.dupont@example.com",
  "password": "password123"
}
```

#### 👤 Utilisateur Normal
```json
{
  "email": "alice@example.com",
  "password": "password123"
}
```

---

## 🆕 Formulaires d'Inscription - Exemples Complets

### Test 1 - Artiste Professionnel
```json
{
  "email": "marie.artiste@gmail.com",
  "username": "marie_art",
  "first_name": "Marie",
  "last_name": "Durand",
  "password": "ArtMix2025!",
  "confirmPassword": "ArtMix2025!",
  "role": "artist"
}
```

**Validation :**
- ✅ Email valide
- ✅ Username 3+ caractères
- ✅ Password 8+ caractères, majuscule, chiffre, spécial
- ✅ Passwords match
- ✅ Force: Très fort (4/4)

---

### Test 2 - Amateur d'Art
```json
{
  "email": "thomas.martin@hotmail.com",
  "username": "thomas_m",
  "first_name": "Thomas",
  "last_name": "Martin",
  "password": "Secure123!",
  "confirmPassword": "Secure123!",
  "role": "user"
}
```

**Validation :**
- ✅ Email valide
- ✅ Force password: Très fort (4/4)
- ✅ Tous les critères remplis

---

### Test 3 - Password Faible (pour tester validation)
```json
{
  "email": "test@test.com",
  "username": "test",
  "first_name": "Test",
  "last_name": "User",
  "password": "12345",
  "confirmPassword": "12345",
  "role": "user"
}
```

**Erreur attendue :**
- ❌ Password trop court (< 8 caractères)
- ❌ Pas de majuscule
- ❌ Pas de caractère spécial
- 🔴 Force: Faible (1/4)

---

### Test 4 - Passwords Non Correspondants
```json
{
  "email": "julie.bernard@yahoo.fr",
  "username": "julie_b",
  "first_name": "Julie",
  "last_name": "Bernard",
  "password": "Password123!",
  "confirmPassword": "Password456!",
  "role": "artist"
}
```

**Erreur attendue :**
- ❌ "Les mots de passe ne correspondent pas"

---

### Test 5 - Email Invalide
```json
{
  "email": "invalid-email",
  "username": "invalid",
  "first_name": "Invalid",
  "last_name": "User",
  "password": "ValidPass123!",
  "confirmPassword": "ValidPass123!",
  "role": "user"
}
```

**Erreur attendue :**
- ❌ "Email invalide"

---

## 🎨 Génération d'Œuvres - Paramètres

### Exemple 1 - Art Abstrait Énergique
```json
{
  "title": "Explosion de Couleurs",
  "description": "Une œuvre abstraite vibrante",
  "style": "abstract",
  "color_palette": "#FF6B6B,#4ECDC4,#45B7D1",
  "mood": "energique",
  "complexity": 8,
  "is_public": true
}
```

### Exemple 2 - Portrait Minimaliste
```json
{
  "title": "Visage Moderne",
  "description": "Portrait épuré et élégant",
  "style": "portrait",
  "color_palette": "#2C3E50,#ECF0F1,#E74C3C",
  "mood": "calme",
  "complexity": 5,
  "is_public": true
}
```

### Exemple 3 - Paysage Complexe
```json
{
  "title": "Montagnes Mystiques",
  "description": "Paysage fantastique avec atmosphère",
  "style": "landscape",
  "color_palette": "#5F27CD,#00D2D3,#FFA502",
  "mood": "mystérieux",
  "complexity": 9,
  "is_public": false
}
```

---

## 🔍 Filtres Galerie

### Paramètres de Recherche
```javascript
// Tous les styles disponibles
const STYLES = [
  'abstract',
  'landscape', 
  'portrait',
  'geometric',
  'surrealist',
  'minimalist',
  'impressionist',
  'cyberpunk'
];

// Exemple de requête avec filtres
const filters = {
  search: "montagne",           // Recherche texte
  style: "landscape",           // Filtre par style
  is_public: true,              // Seulement publiques
  ordering: "-created_at"       // Plus récentes en premier
};
```

---

## 📊 Réponses API Attendues

### POST /api/auth/register/
**Request:**
```json
{
  "email": "newuser@example.com",
  "username": "newuser",
  "first_name": "New",
  "last_name": "User",
  "password": "SecurePass123!",
  "confirmPassword": "SecurePass123!",
  "role": "user"
}
```

**Response Success (201):**
```json
{
  "user": {
    "id": 8,
    "email": "newuser@example.com",
    "nom": "New User",
    "role": "utilisateur",
    "bio": "",
    "photo": null,
    "preferences": {},
    "is_active": true,
    "artwork_count": 0,
    "customization_count": 0
  },
  "tokens": {
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
  },
  "message": "Inscription réussie ! Bienvenue sur ArtMix."
}
```

**Response Error (400):**
```json
{
  "email": ["Un utilisateur avec cet email existe déjà."],
  "username": ["Ce nom d'utilisateur est déjà pris."]
}
```

---

### POST /api/auth/login/
**Request:**
```json
{
  "email": "admin@artmix.com",
  "password": "admin123"
}
```

**Response Success (200):**
```json
{
  "user": {
    "id": 1,
    "email": "admin@artmix.com",
    "nom": "Admin ArtMix",
    "role": "administrateur",
    "artwork_count": 5,
    "customization_count": 2
  },
  "tokens": {
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
  },
  "message": "Bienvenue Admin ArtMix !"
}
```

**Response Error (400):**
```json
{
  "non_field_errors": ["Email ou mot de passe incorrect."]
}
```

---

### GET /api/artworks/
**Response (200):**
```json
[
  {
    "id": 1,
    "title": "Abstract Sunrise",
    "description": "A vibrant abstract piece",
    "image": "/media/artworks/artwork_abstract_1.png",
    "style": "abstract",
    "creator": 2,
    "creator_name": "Jean Dupont",
    "creator_email": "jean.dupont@example.com",
    "generation_parameters": {
      "style": "abstract",
      "color_palette": "#FF5733,#33FF57,#3357FF",
      "mood": "energique",
      "complexity": 7
    },
    "is_public": true,
    "created_at": "2025-10-20T10:30:00Z",
    "customization_count": 3
  }
]
```

---

## 🧪 Scénarios de Test Complets

### Scénario 1 : Nouvel Utilisateur
1. **Aller sur /register**
2. **Remplir le formulaire :**
   - Email: `sarah.leroy@gmail.com`
   - Username: `sarah_leroy`
   - Prénom: `Sarah`
   - Nom: `Leroy`
   - Password: `ArtMix2025!`
   - Confirm: `ArtMix2025!`
   - Rôle: `Amateur d'art`
3. **Observer :**
   - 🟢 Barre de force à 100% (Très fort)
   - ✅ Tous les critères verts
4. **Soumettre**
5. **Redirection vers /profile**

---

### Scénario 2 : Login Utilisateur Existant
1. **Aller sur /login**
2. **Credentials :**
   - Email: `alice@example.com`
   - Password: `password123`
3. **Cliquer "Se connecter"**
4. **Toast :** "Bienvenue Alice Wonderland !"
5. **Redirection vers /gallery**

---

### Scénario 3 : Génération d'Art
1. **Login avec admin@artmix.com**
2. **Aller sur /generator**
3. **Paramètres :**
   - Titre: "Cyberpunk City"
   - Style: Cyberpunk
   - Couleurs: #00FFFF, #FF00FF, #FFFF00
   - Mood: Futuriste
   - Complexity: 8
4. **Générer**
5. **Voir l'artwork dans /gallery**

---

## 💡 Tips de Test

### Force de Mot de Passe
| Force | Couleur | Critères |
|-------|---------|----------|
| Faible | 🔴 Rouge | 1/4 critère |
| Moyen | 🟠 Orange | 2/4 critères |
| Fort | 🟡 Jaune | 3/4 critères |
| Très fort | 🟢 Vert | 4/4 critères |

### Erreurs API Courantes
```javascript
// Email déjà utilisé
{
  "email": ["Un utilisateur avec cet email existe déjà."]
}

// Username trop court
{
  "username": ["Minimum 3 caractères requis."]
}

// Passwords ne correspondent pas
{
  "password": ["Les mots de passe ne correspondent pas."]
}

// Token expiré
{
  "detail": "Token is invalid or expired",
  "code": "token_not_valid"
}
```

---

## 🎯 Endpoints Disponibles

### Auth
- `POST /api/auth/register/` - Inscription
- `POST /api/auth/login/` - Connexion
- `POST /api/auth/logout/` - Déconnexion
- `GET /api/auth/me/` - Profil actuel
- `PUT /api/auth/me/` - Modifier profil

### Artworks
- `GET /api/artworks/` - Liste œuvres
- `POST /api/artworks/` - Créer œuvre
- `GET /api/artworks/{id}/` - Détail
- `GET /api/artworks/my_artworks/` - Mes œuvres
- `GET /api/artworks/styles/` - Liste styles

### Admin
- `GET /api/admin/dashboard/` - Stats admin

---

**🚀 Prêt pour les tests !**

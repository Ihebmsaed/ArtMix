# 🎨 Guide de Migration Frontend Django → React

## ✅ Backend API - DÉJÀ CONFIGURÉ

Votre API Django REST est prête et fonctionnelle avec :

- ✅ **Django REST Framework** installé
- ✅ **JWT Authentication** configurée
- ✅ **CORS** activé pour React
- ✅ **Serializers** pour tous les modèles
- ✅ **ViewSets** et endpoints API complets
- ✅ **Permissions** et filtres

### Endpoints API Disponibles

#### Authentification
- `POST /api/auth/register/` - Inscription
- `POST /api/auth/login/` - Connexion (retourne tokens JWT)
- `POST /api/auth/logout/` - Déconnexion
- `GET /api/auth/me/` - Utilisateur connecté
- `POST /api/auth/token/refresh/` - Rafraîchir token

#### Œuvres d'Art
- `GET /api/artworks/` - Liste des œuvres (avec filtres)
- `POST /api/artworks/` - Créer une œuvre (génération IA)
- `GET /api/artworks/{id}/` - Détails d'une œuvre
- `PUT /api/artworks/{id}/` - Modifier
- `DELETE /api/artworks/{id}/` - Supprimer
- `GET /api/artworks/styles/` - Statistiques par style
- `GET /api/artworks/my_artworks/` - Mes œuvres

#### Personnalisations
- `GET /api/customizations/` - Liste
- `POST /api/customizations/` - Créer (génération variation)
- `GET /api/customizations/{id}/` - Détails
- `DELETE /api/customizations/{id}/` - Supprimer

#### Réclamations
- `GET /api/complaints/` - Liste
- `POST /api/complaints/` - Créer (catégorisation IA auto)
- `GET /api/complaints/{id}/` - Détails
- `PUT /api/complaints/{id}/respond/` - Répondre (admin)

#### Admin & IA
- `GET /api/admin/dashboard/` - Statistiques complètes
- `GET /api/ai/recommendations/` - Recommandations personnalisées
- `POST /api/ai/analyze-emotion/` - Analyser émotion d'une œuvre

#### Users
- `GET /api/users/` - Liste (admin)
- `GET /api/users/{id}/` - Détails
- `PUT /api/users/{id}/` - Modifier profil
- `GET /api/users/{id}/artworks/` - Œuvres de l'utilisateur
- `GET /api/users/{id}/customizations/` - Personnalisations

---

## 🚀 Option 1 : Frontend React Complet (Recommandé)

### Étape 1 : Créer le projet React

```bash
# Dans C:\Users\iheb msaed\Desktop\
npm create vite@latest artmix-react -- --template react
cd artmix-react
```

### Étape 2 : Installer les dépendances

```bash
npm install react-router-dom axios @tanstack/react-query framer-motion
npm install react-hot-toast react-icons lucide-react
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
```

### Étape 3 : Structure du Projet React

```
artmix-react/
├── src/
│   ├── api/
│   │   ├── axios.js           # Configuration Axios + intercepteurs JWT
│   │   └── endpoints.js       # Tous les appels API
│   ├── components/
│   │   ├── layout/
│   │   │   ├── Navbar.jsx
│   │   │   ├── Footer.jsx
│   │   │   └── Layout.jsx
│   │   ├── ui/
│   │   │   ├── Button.jsx
│   │   │   ├── Card.jsx
│   │   │   ├── Modal.jsx
│   │   │   ├── Input.jsx
│   │   │   └── Loading.jsx
│   │   ├── art/
│   │   │   ├── ArtCard.jsx
│   │   │   ├── StyleSelector.jsx
│   │   │   ├── ArtPreview.jsx
│   │   │   └── FilterBar.jsx
│   │   └── admin/
│   │       ├── StatsCard.jsx
│   │       └── DataTable.jsx
│   ├── pages/
│   │   ├── Home.jsx
│   │   ├── Gallery.jsx
│   │   ├── Generator.jsx
│   │   ├── ArtworkDetail.jsx
│   │   ├── Profile.jsx
│   │   ├── Login.jsx
│   │   ├── Register.jsx
│   │   ├── AdminDashboard.jsx
│   │   └── Complaints.jsx
│   ├── context/
│   │   └── AuthContext.jsx   # Gestion Auth + JWT
│   ├── hooks/
│   │   ├── useAuth.js
│   │   ├── useArtworks.js
│   │   └── useToast.js
│   ├── utils/
│   │   ├── constants.js
│   │   └── helpers.js
│   ├── App.jsx
│   ├── main.jsx
│   └── index.css
└── package.json
```

### Étape 4 : Configuration TailwindCSS

Modifiez `tailwind.config.js` :

```javascript
/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#f0f9ff',
          500: '#3b82f6',
          600: '#2563eb',
          700: '#1d4ed8',
        },
        secondary: {
          500: '#8b5cf6',
          600: '#7c3aed',
        }
      },
      animation: {
        'fade-in': 'fadeIn 0.5s ease-in',
        'slide-up': 'slideUp 0.5s ease-out',
      },
      keyframes: {
        fadeIn: {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
        slideUp: {
          '0%': { transform: 'translateY(20px)', opacity: '0' },
          '100%': { transform: 'translateY(0)', opacity: '1' },
        }
      }
    },
  },
  plugins: [],
}
```

### Étape 5 : Variables d'Environnement

Créez `.env` :

```env
VITE_API_URL=http://127.0.0.1:8000/api
VITE_MEDIA_URL=http://127.0.0.1:8000/media
```

### Étape 6 : Exemple de Fichiers Clés

#### `src/api/axios.js`

```javascript
import axios from 'axios';

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Intercepteur pour ajouter le token JWT
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Intercepteur pour refresh token
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;
    
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;
      
      const refreshToken = localStorage.getItem('refresh_token');
      if (refreshToken) {
        try {
          const response = await axios.post(
            `${import.meta.env.VITE_API_URL}/auth/token/refresh/`,
            { refresh: refreshToken }
          );
          
          localStorage.setItem('access_token', response.data.access);
          originalRequest.headers.Authorization = `Bearer ${response.data.access}`;
          return api(originalRequest);
        } catch (refreshError) {
          localStorage.clear();
          window.location.href = '/login';
        }
      }
    }
    
    return Promise.reject(error);
  }
);

export default api;
```

#### `src/context/AuthContext.jsx`

```javascript
import { createContext, useState, useEffect } from 'react';
import api from '../api/axios';
import toast from 'react-hot-toast';

export const AuthContext = createContext();

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadUser();
  }, []);

  const loadUser = async () => {
    const token = localStorage.getItem('access_token');
    if (token) {
      try {
        const response = await api.get('/auth/me/');
        setUser(response.data);
      } catch (error) {
        localStorage.clear();
      }
    }
    setLoading(false);
  };

  const login = async (email, password) => {
    try {
      const response = await api.post('/auth/login/', { email, password });
      localStorage.setItem('access_token', response.data.tokens.access);
      localStorage.setItem('refresh_token', response.data.tokens.refresh);
      setUser(response.data.user);
      toast.success(response.data.message);
      return true;
    } catch (error) {
      toast.error(error.response?.data?.non_field_errors?.[0] || 'Erreur de connexion');
      return false;
    }
  };

  const register = async (data) => {
    try {
      const response = await api.post('/auth/register/', data);
      localStorage.setItem('access_token', response.data.tokens.access);
      localStorage.setItem('refresh_token', response.data.tokens.refresh);
      setUser(response.data.user);
      toast.success(response.data.message);
      return true;
    } catch (error) {
      const errors = error.response?.data;
      if (errors) {
        Object.values(errors).forEach(err => {
          toast.error(Array.isArray(err) ? err[0] : err);
        });
      }
      return false;
    }
  };

  const logout = async () => {
    const refreshToken = localStorage.getItem('refresh_token');
    if (refreshToken) {
      try {
        await api.post('/auth/logout/', { refresh_token: refreshToken });
      } catch (error) {
        console.error('Logout error:', error);
      }
    }
    localStorage.clear();
    setUser(null);
    toast.success('Déconnexion réussie');
  };

  return (
    <AuthContext.Provider value={{ user, login, register, logout, loading }}>
      {children}
    </AuthContext.Provider>
  );
};
```

#### `src/pages/Generator.jsx` (Exemple)

```javascript
import { useState } from 'react';
import { useMutation } from '@tanstack/react-query';
import api from '../api/axios';
import toast from 'react-hot-toast';
import { motion } from 'framer-motion';

const STYLES = [
  'geometric', 'abstract', 'impressionist', 'surreal', 
  'minimalist', 'cyberpunk', 'nature', 'cosmic'
];

const MOODS = ['calme', 'énergique', 'mystérieux', 'joyeux', 'mélancolique'];

export default function Generator() {
  const [formData, setFormData] = useState({
    title: '',
    description: '',
    style: 'geometric',
    color_palette: '#FF5733,#33FF57,#3357FF',
    mood: 'énergique',
    complexity: 5,
    is_public: true,
  });

  const [preview, setPreview] = useState(null);

  const generateMutation = useMutation({
    mutationFn: async (data) => {
      const response = await api.post('/artworks/', data);
      return response.data;
    },
    onSuccess: (data) => {
      toast.success('Œuvre créée avec succès ! 🎨');
      setPreview(`${import.meta.env.VITE_MEDIA_URL}/${data.image}`);
    },
    onError: (error) => {
      toast.error('Erreur lors de la génération');
      console.error(error);
    }
  });

  const handleSubmit = (e) => {
    e.preventDefault();
    generateMutation.mutate(formData);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-50 to-blue-50 py-12 px-4">
      <div className="max-w-6xl mx-auto">
        <motion.h1 
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-4xl font-bold text-center mb-8"
        >
          🎨 Générateur d'Art IA
        </motion.h1>

        <div className="grid md:grid-cols-2 gap-8">
          {/* Formulaire */}
          <motion.div 
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            className="bg-white rounded-2xl shadow-xl p-6"
          >
            <form onSubmit={handleSubmit} className="space-y-4">
              <div>
                <label className="block text-sm font-medium mb-2">Titre</label>
                <input
                  type="text"
                  value={formData.title}
                  onChange={(e) => setFormData({...formData, title: e.target.value})}
                  className="w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-purple-500"
                  required
                />
              </div>

              <div>
                <label className="block text-sm font-medium mb-2">Style</label>
                <select
                  value={formData.style}
                  onChange={(e) => setFormData({...formData, style: e.target.value})}
                  className="w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-purple-500"
                >
                  {STYLES.map(style => (
                    <option key={style} value={style}>
                      {style.charAt(0).toUpperCase() + style.slice(1)}
                    </option>
                  ))}
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium mb-2">Humeur</label>
                <select
                  value={formData.mood}
                  onChange={(e) => setFormData({...formData, mood: e.target.value})}
                  className="w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-purple-500"
                >
                  {MOODS.map(mood => (
                    <option key={mood} value={mood}>{mood}</option>
                  ))}
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium mb-2">
                  Complexité: {formData.complexity}
                </label>
                <input
                  type="range"
                  min="1"
                  max="10"
                  value={formData.complexity}
                  onChange={(e) => setFormData({...formData, complexity: parseInt(e.target.value)})}
                  className="w-full"
                />
              </div>

              <div className="flex items-center">
                <input
                  type="checkbox"
                  id="public"
                  checked={formData.is_public}
                  onChange={(e) => setFormData({...formData, is_public: e.target.checked})}
                  className="mr-2"
                />
                <label htmlFor="public">Rendre publique</label>
              </div>

              <button
                type="submit"
                disabled={generateMutation.isPending}
                className="w-full bg-gradient-to-r from-purple-600 to-blue-600 text-white py-3 rounded-lg font-semibold hover:shadow-lg transition disabled:opacity-50"
              >
                {generateMutation.isPending ? '⏳ Génération...' : '✨ Générer l\'œuvre'}
              </button>
            </form>
          </motion.div>

          {/* Aperçu */}
          <motion.div 
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            className="bg-white rounded-2xl shadow-xl p-6"
          >
            <h2 className="text-2xl font-bold mb-4">Aperçu</h2>
            <div className="aspect-square bg-gray-100 rounded-lg flex items-center justify-center">
              {preview ? (
                <img src={preview} alt="Generated art" className="w-full h-full object-cover rounded-lg" />
              ) : (
                <p className="text-gray-400">Votre œuvre apparaîtra ici</p>
              )}
            </div>
          </motion.div>
        </div>
      </div>
    </div>
  );
}
```

---

## 🎯 Option 2 : Templates Django avec API (Hybride)

Si vous préférez garder les templates Django mais améliorer l'UX :

### 1. Utiliser Fetch API dans `static/js/main.js`

```javascript
// Configuration API
const API_URL = 'http://127.0.0.1:8000/api';

// Helper pour récupérer le token
function getAuthToken() {
  return localStorage.getItem('access_token');
}

// Exemple : Charger la galerie dynamiquement
async function loadGallery(filters = {}) {
  const params = new URLSearchParams(filters);
  
  try {
    const response = await fetch(`${API_URL}/artworks/?${params}`, {
      headers: {
        'Authorization': `Bearer ${getAuthToken()}`,
      }
    });
    
    const data = await response.json();
    renderArtworks(data.results);
  } catch (error) {
    console.error('Erreur:', error);
  }
}

// Génération d'art avec AJAX
async function generateArt(formData) {
  const response = await fetch(`${API_URL}/artworks/`, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${getAuthToken()}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(formData),
  });
  
  return await response.json();
}
```

### 2. Moderniser les Templates avec Alpine.js

```html
<!-- Dans base.html, ajoutez Alpine.js -->
<script defer src="https://cdn.jsdelivr.net/npm/alpinejs@3.x.x/dist/cdn.min.js"></script>

<!-- Exemple de composant réactif -->
<div x-data="artGenerator()">
  <select x-model="style" @change="updatePreview()">
    <option value="geometric">Géométrique</option>
    <option value="abstract">Abstrait</option>
  </select>
  
  <input type="range" x-model="complexity" min="1" max="10">
  <span x-text="complexity"></span>
  
  <button @click="generate()" :disabled="loading">
    <span x-show="!loading">Générer</span>
    <span x-show="loading">Génération...</span>
  </button>
  
  <img x-show="preview" :src="preview" alt="Aperçu">
</div>

<script>
function artGenerator() {
  return {
    style: 'geometric',
    complexity: 5,
    loading: false,
    preview: null,
    
    async generate() {
      this.loading = true;
      try {
        const response = await fetch('/api/artworks/', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          },
          body: JSON.stringify({
            style: this.style,
            complexity: this.complexity,
            title: 'Mon œuvre',
          })
        });
        const data = await response.json();
        this.preview = data.image;
      } finally {
        this.loading = false;
      }
    }
  }
}
</script>
```

---

## 📊 Comparaison des Options

| Critère | React Full SPA | Django + Alpine.js |
|---------|----------------|-------------------|
| **UX Moderne** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| **Performance** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Temps Dev** | 2-3 jours | 1 jour |
| **Complexité** | Moyenne | Faible |
| **SEO** | Bon (avec SSR) | Excellent |
| **Scalabilité** | Excellente | Bonne |

---

## 🚀 Prochaines Étapes Recommandées

### Immédiates
1. ✅ **Backend API déjà prêt** - Testez avec Postman/ThunderClient
2. 📦 Choisir Option 1 (React) ou Option 2 (Alpine.js)
3. 🎨 Commencer par la page de génération (impact UX maximum)

### Court Terme
1. Authentification JWT dans le frontend
2. Galerie avec filtres temps réel
3. Dashboard utilisateur interactif

### Moyen Terme
1. WebSocket pour génération en temps réel
2. Système de likes/favoris
3. Partage social d'œuvres

---

## 💡 Conseils

- **Testez l'API** d'abord avec Postman avant d'intégrer
- **Commencez petit** : une page à la fois
- **Utilisez React Query** pour le cache et la synchronisation
- **Framer Motion** pour des animations professionnelles
- **TailwindCSS** pour un design rapide et moderne

---

## 📞 Besoin d'Aide ?

Je peux vous aider à :
- Créer un composant React spécifique
- Déboguer l'API
- Optimiser les performances
- Ajouter des fonctionnalités

**Demandez-moi de créer un fichier spécifique et je le ferai !** 🚀

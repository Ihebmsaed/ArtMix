/**
 * Contexte d'authentification pour ArtMix
 * Gère la connexion, l'inscription et la déconnexion avec JWT
 */

import { createContext, useState, useEffect, useContext } from 'react';
import api from '../api/axios';
import toast from 'react-hot-toast';

const AuthContext = createContext();

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  // Charger l'utilisateur au démarrage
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
        console.error('Erreur chargement utilisateur:', error);
        localStorage.clear();
      }
    }
    setLoading(false);
  };

  const login = async (email, password) => {
    try {
      const response = await api.post('/auth/login/', { email, password });
      
      const { user: userData, tokens } = response.data;
      
      localStorage.setItem('access_token', tokens.access);
      localStorage.setItem('refresh_token', tokens.refresh);
      
      setUser(userData);
      toast.success(response.data.message || `Bienvenue ${userData.full_name} !`);
      
      return { success: true, user: userData };
    } catch (error) {
      const errorMessage = 
        error.response?.data?.non_field_errors?.[0] ||
        error.response?.data?.detail ||
        'Erreur de connexion';
      
      toast.error(errorMessage);
      return { success: false, error: errorMessage };
    }
  };

  const register = async (data) => {
    try {
      const response = await api.post('/auth/register/', data);
      
      const { user: userData, tokens } = response.data;
      
      localStorage.setItem('access_token', tokens.access);
      localStorage.setItem('refresh_token', tokens.refresh);
      
      setUser(userData);
      toast.success(response.data.message || 'Inscription réussie ! Bienvenue sur ArtMix.');
      
      return { success: true, user: userData };
    } catch (error) {
      const errors = error.response?.data;
      
      if (errors) {
        // Afficher toutes les erreurs
        Object.entries(errors).forEach(([field, messages]) => {
          const message = Array.isArray(messages) ? messages[0] : messages;
          toast.error(`${field}: ${message}`);
        });
      } else {
        toast.error('Erreur lors de l\'inscription');
      }
      
      return { success: false, errors };
    }
  };

  const logout = async () => {
    const refreshToken = localStorage.getItem('refresh_token');
    
    if (refreshToken) {
      try {
        await api.post('/auth/logout/', { refresh_token: refreshToken });
      } catch (error) {
        console.error('Erreur lors de la déconnexion:', error);
      }
    }
    
    localStorage.clear();
    setUser(null);
    toast.success('Déconnexion réussie');
  };

  const updateUser = (userData) => {
    setUser(userData);
  };

  const value = {
    user,
    loading,
    login,
    register,
    logout,
    updateUser,
    isAuthenticated: !!user,
    isAdmin: user?.role === 'admin',
    isArtist: user?.role === 'artist',
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
};

export default AuthContext;

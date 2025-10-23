/**
 * Barre de navigation principale ArtMix
 */

import { Link } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import { Palette, LogOut, User, Sparkles, Image, Home } from 'lucide-react';

export default function Navbar() {
  const { user, logout, isAuthenticated } = useAuth();

  return (
    <nav className="bg-gradient-to-r from-purple-900 via-blue-900 to-indigo-900 shadow-lg sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          {/* Logo */}
          <div className="flex items-center">
            <Link to="/" className="flex items-center space-x-2 group">
              <Palette className="h-8 w-8 text-white group-hover:text-purple-300 transition" />
              <span className="text-2xl font-bold text-white">
                Art<span className="text-purple-300">Mix</span>
              </span>
            </Link>
          </div>

          {/* Navigation centrale */}
          <div className="hidden md:flex items-center space-x-6">
            <Link
              to="/"
              className="flex items-center space-x-1 text-white hover:text-purple-300 transition"
            >
              <Home className="h-5 w-5" />
              <span>Accueil</span>
            </Link>
            
            <Link
              to="/gallery"
              className="flex items-center space-x-1 text-white hover:text-purple-300 transition"
            >
              <Image className="h-5 w-5" />
              <span>Galerie</span>
            </Link>

            {isAuthenticated && (
              <Link
                to="/generator"
                className="flex items-center space-x-1 text-white hover:text-purple-300 transition"
              >
                <Sparkles className="h-5 w-5" />
                <span>Générateur</span>
              </Link>
            )}
          </div>

          {/* Actions utilisateur */}
          <div className="flex items-center space-x-4">
            {isAuthenticated ? (
              <>
                <Link
                  to="/profile"
                  className="flex items-center space-x-2 bg-white/10 hover:bg-white/20 px-4 py-2 rounded-lg transition"
                >
                  <User className="h-5 w-5 text-white" />
                  <span className="text-white hidden sm:inline">{user?.full_name}</span>
                </Link>
                
                <button
                  onClick={logout}
                  className="flex items-center space-x-2 bg-red-500 hover:bg-red-600 px-4 py-2 rounded-lg transition text-white"
                >
                  <LogOut className="h-5 w-5" />
                  <span className="hidden sm:inline">Déconnexion</span>
                </button>
              </>
            ) : (
              <>
                <Link
                  to="/login"
                  className="text-white hover:text-purple-300 transition px-4 py-2"
                >
                  Connexion
                </Link>
                <Link
                  to="/register"
                  className="bg-purple-600 hover:bg-purple-700 text-white px-4 py-2 rounded-lg transition"
                >
                  Inscription
                </Link>
              </>
            )}
          </div>
        </div>
      </div>
    </nav>
  );
}
